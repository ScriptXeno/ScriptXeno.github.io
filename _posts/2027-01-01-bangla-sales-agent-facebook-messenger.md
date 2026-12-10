---
title: "Build a Bangla Sales Agent for Facebook Messenger: Comment-to-DM, Voice Notes and Courier Booking"
seo_title: "Build a Bangla Facebook Messenger Sales Bot in Node.js (2027)"
description: "Build a Messenger sales agent for Bangladeshi f-commerce in Node.js: webhooks, comment-to-DM private replies, Bangla and Banglish replies, voice notes, Steadfast booking."
author: tarek
guest: true
date: 2027-01-01 09:00:00 +0530
categories: [AI Agents, automation]
tags: [chatbot, ai agents, automation, facebook messenger, messenger platform, webhooks, node.js, f-commerce, bangla nlp, courier api]
hub: self-hosted-automation
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-01-bangla-sales-agent-facebook-messenger-images@main/2027-01-01-bangla-sales-agent-facebook-messenger.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-01-bangla-sales-agent-facebook-messenger-images@main/thumb-800w.webp
  alt: "A Messenger conversation in Bangla moving from a product comment to a booked courier parcel with a tracking ID"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
If you sell on Facebook in Bangladesh, you already know the shape of the work. A customer comments "দাম কত?" under a product photo at 11 pm. Another sends a voice note in Banglish asking whether the XL size is in stock. A third writes "order korte chai" and then disappears for two days, and by the time you reply, they have bought from someone else.

The selling happens in Messenger, not on a website and not in email. So the sales agent that matters is the one that lives inside Messenger, understands Bangla, and can carry a conversation all the way to a booked courier parcel.

> *Guest post by MD Tarek, who builds Messenger commerce tools for Bangladeshi sellers. ScriptXeno checked the API calls against Meta's and Steadfast's current documentation and edited for house style.*

This guide shows how to build that agent yourself with your own stack: the Meta Messenger Platform, a small Node.js webhook server, a speech-to-text service for voice notes, and the booking APIs of Bangladeshi couriers. You don't need a framework, and you don't need to buy a platform to follow along. I'll be honest about the parts that are genuinely hard (Meta's app review, Bangla language handling and webhook reliability), because those decide whether the system survives its first month in production.

## Key takeaways

- A Messenger sales agent is a chain of five jobs: catch buying comments, answer in Bangla/Banglish/English, understand voice notes and photos, take the order, and book the courier.
- Comment-to-DM uses the Send API with `recipient.comment_id`. You get **one** private reply per comment, within **7 days** of the comment. If the customer answers, the normal 24-hour messaging window opens.
- Always answer prices and stock from your own database. Never let a language model quote a price from memory.
- Acknowledge every webhook with `200 OK` first, verify the `X-Hub-Signature-256` header, and deduplicate events, or customers get the same reply twice.
- Check a phone number's delivery history before booking a cash-on-delivery parcel. One refused parcel costs you the delivery fee in both directions.

## 1. What the agent actually has to do

Before writing any code, define the job precisely. A Bangla sales agent for a Facebook Page needs to do five things, in order:

1. **Watch the Page's posts** for comments such as "price?", "দাম কত?" or "available?", reply publicly, then move the conversation into a private DM.
2. **Answer product questions** in Messenger in Bangla, Banglish (Bangla written in Latin letters) and English, often in the same conversation.
3. **Understand photos and voice notes**, because many Bangladeshi shoppers send a screenshot of the product they want, or a voice note instead of typing.
4. **Take an order**: name, phone number, address, and cash-on-delivery confirmation.
5. **Check the buyer and book the courier**, so a parcel is created without the seller copying details into another app by hand.

Everything else (catalogues, payment links, analytics) is optional. If your agent does these five things reliably, it earns its keep. If it does only the first two, it's still useful, but it's a chatbot, not a sales agent.

## 2. The pieces you need

The architecture is small:

- **A Facebook Page and a Meta developer app.** For messaging you need `pages_messaging` and `pages_manage_metadata`. To read comments and reply to them you also need `pages_read_engagement`, `pages_read_user_content` and `pages_manage_engagement`.
- **A webhook server**: a Node.js (Express) or Python (FastAPI) app on any VPS with a public HTTPS URL. A small VPS is enough; this workload is light.
- **A Page access token**, generated after the Page grants your app permission.
- **A speech-to-text service** for voice notes (see section 6).
- **Courier API credentials** from Steadfast and/or Pathao.
- **A product store**: even a JSON file or a small database table with product name, price, sizes and stock status. Don't skip this. An agent that answers from memory instead of a real stock list will invent prices, and invented prices cost you customers.

Keep the server stateless where you can. Store conversation state (which product the customer is asking about, whether an order is in progress) in a small database. SQLite is fine to start; move to PostgreSQL when you grow.

## 3. Setting up the webhook

Messenger talks to your server through webhooks. When a customer messages your Page or comments on a post, Meta sends an HTTP POST to a URL you registered. Your server first proves it owns that URL through a verification handshake, then handles the events.

### Verification

When you register the webhook in the Meta app dashboard, Meta sends a GET request with `hub.mode`, `hub.verify_token` and `hub.challenge`. Your server checks the token against a secret you chose and echoes the challenge back. That's the whole handshake:

```js
// webhook.js — Express verification endpoint
const express = require('express');
const app = express();

const VERIFY_TOKEN = process.env.META_VERIFY_TOKEN; // your own secret string

app.get('/webhook', (req, res) => {
  const mode = req.query['hub.mode'];
  const token = req.query['hub.verify_token'];
  const challenge = req.query['hub.challenge'];

  if (mode === 'subscribe' && token === VERIFY_TOKEN) {
    return res.status(200).send(challenge);
  }
  return res.sendStatus(403);
});

app.listen(process.env.PORT || 3000, () => {
  console.log('Webhook server listening');
});
```

Keep `META_VERIFY_TOKEN` in an environment variable, never in the code. The endpoint is public by design, so the token is the only thing standing between you and someone else verifying a URL against your app.

### Verifying the request signature

Meta signs every webhook POST with an `X-Hub-Signature-256` header: an HMAC-SHA256 of the raw request body, keyed with your app secret. If you skip this check, anyone who guesses your webhook URL can send you fake orders. Capture the raw body while parsing JSON, then compare in constant time:

```js
const crypto = require('crypto');

app.use(express.json({
  verify: (req, res, buf) => { req.rawBody = buf; },
}));

function isFromMeta(req) {
  const header = req.get('X-Hub-Signature-256') || '';
  const expected = 'sha256=' + crypto
    .createHmac('sha256', process.env.META_APP_SECRET)
    .update(req.rawBody)
    .digest('hex');
  return header.length === expected.length &&
    crypto.timingSafeEqual(Buffer.from(header), Buffer.from(expected));
}
```

This belongs in production from day one, not after the first incident.

### Subscribing to the right events

In the app dashboard, under **Webhooks → Page**, subscribe to the events your agent needs. The minimum useful set:

- `messages`: incoming DMs to the Page.
- `messaging_postbacks`: button taps inside Messenger (for example, a "Confirm order" button).
- `feed`: comments and reactions on the Page's posts. This is what powers comment-to-DM.

Subscribe to `feed` only after your comment handler works, because every comment and reaction on every post will start arriving at your server. Filter early and ignore what you don't need.

### Receiving events

Every event arrives as a POST to the same URL. The body has a standard shape: an `entry` array, each with a `messaging` array for DMs or a `changes` array for feed events. Answer `200 OK` immediately and do the real work afterwards. If your handler is slow, Meta retries the delivery and your customer gets the same reply twice.

```js
app.post('/webhook', async (req, res) => {
  if (!isFromMeta(req)) return res.sendStatus(401);

  // Acknowledge first, process second: slow replies cause duplicate deliveries.
  res.status(200).send('EVENT_RECEIVED');

  const body = req.body;
  if (body.object !== 'page') return;

  for (const entry of body.entry || []) {
    // Incoming Messenger messages
    for (const event of entry.messaging || []) {
      await handleMessage(event).catch(console.error);
    }
    // Feed events: comments, reactions, post mentions
    for (const change of entry.changes || []) {
      await handleFeedChange(entry, change).catch(console.error);
    }
  }
});
```

## 4. Comment-to-DM: the highest-value feature

Comment-to-DM is the single most valuable automation for a Bangladeshi f-commerce seller, because that's where the demand shows up. A shopper comments under a photo; the agent replies publicly so other shoppers see the Page is responsive, then immediately sends a private message with the product details and a way to order.

The flow:

1. A `feed` webhook event arrives with `field === 'feed'` and `value.item === 'comment'`.
2. You check that the comment is on your Page's post, that it isn't from the Page itself, and that the text looks like a buying question (price, stock, size, "order", or their Bangla equivalents).
3. You post a short public reply on the comment through the Graph API.
4. You send a **private reply** through the Send API, addressing it to the comment instead of to a person: `recipient: { comment_id }`.

The private reply is the part people get wrong. You don't need the customer to message you first. You do get exactly one private reply per comment, and it must go out within 7 days of the comment. (Older tutorials use a `/{comment-id}/private_replies` edge; that's the retired Graph API version of the same feature, so use the Send API.)

```js
// comment-to-dm.js — public reply, then one private reply to the commenter
async function handleFeedChange(entry, change) {
  const value = change.value;
  if (change.field !== 'feed') return;
  if (value.item !== 'comment' || value.verb !== 'add') return;
  if (value.from.id === entry.id) return; // ignore the Page's own comments

  const text = (value.message || '').toLowerCase();
  const isBuyingQuestion =
    /(price|দাম|dam|available|stock|size|order|অর্ডার|koto|কত)/.test(text);
  if (!isBuyingQuestion) return;

  const product = matchProductFromPost(value.post_id); // your own lookup
  if (!product) return;

  // 1. Public reply so the thread looks alive
  await graphPost(`/${value.comment_id}/comments`, {
    message: `ধন্যবাদ! ${product.name}-এর দাম ৳${product.price}। বিস্তারিত ইনবক্সে পাঠিয়ে দিয়েছি।`,
  });

  // 2. Private reply: one message, addressed to the comment
  await graphPost('/me/messages', {
    recipient: { comment_id: value.comment_id },
    message: {
      text: `আসসালামু আলাইকুম! আপনি ${product.name} সম্পর্কে জানতে চেয়েছিলেন।\n\n` +
        `দাম: ৳${product.price}\nসাইজ: ${product.sizes.join(', ')}\n` +
        `ডেলিভারি: ঢাকার ভিতরে ৳${product.dhakaFee}, ঢাকার বাইরে ৳${product.outsideFee}\n\n` +
        `অর্ডার করতে আপনার নাম, মোবাইল নম্বর ও ঠিকানা লিখে পাঠান।`,
    },
  });
}
```

`graphPost` is a small wrapper around `fetch` that calls `https://graph.facebook.com/<version><path>` with your Page access token. A few practical notes from running this in the real world:

- **Deduplicate.** Meta can deliver the same comment event more than once. Keep a small table of comment IDs you've already handled and skip repeats.
- **Rate-limit yourself.** If a post goes viral, hundreds of comments can arrive in minutes. Queue the replies and send a few per second rather than all at once. Flooding the Send API is the fastest way to get your Page restricted.
- **Don't reply to everything.** A comment saying only "nice" or a single emoji doesn't need a DM. A DM sent to someone who wasn't asking to buy feels like spam, and customers report spam.
- **Know the messaging windows.** The private reply is a single message. Once the customer replies to it, the standard 24-hour window opens and you can carry on the conversation. Don't keep messaging someone who has gone quiet.

## 5. Answering in Bangla, Banglish and English

The hardest language problem in this system isn't Bangla itself. It's the mixing. A typical conversation goes "দাম কত ভাইয়া?", then "XL hobe?", then "delivery charge koto?": Bangla script, then Latin-script Banglish, then English words, all in one thread. An agent that handles only one script will fail in the middle of real conversations.

There are three honest approaches; pick based on how much you want to build:

- **Keyword and intent matching.** For a small shop with a dozen products, this works better than people expect. Map common phrases to intents (price, stock, size, delivery time, delivery charge, COD availability, order) in all three scripts. A phrase list of fifty or sixty entries covers most of what customers ask. It's cheap, fast and completely predictable. Its limit is that it can't handle a genuinely new question, so always give the customer a path to a human ("আমাদের টিমকে জানাচ্ছি, একটু অপেক্ষা করুন").
- **A large language model with your product data.** Feed the model your actual product list, prices and stock status as context, and instruct it to answer only from that data. This handles mixed language far better than keyword matching, because modern models read Banglish fluently. The risk is hallucination: the model will invent a price if your context is incomplete. The fix is structural, not a better prompt. Always look up prices and stock from your database and pass them in; never let the model quote a price from its own memory.
- **A hybrid.** Keyword matching first for the common questions (price, stock, delivery), the model only for everything else, with a strict rule that the model may not state prices or availability. This is what most production systems end up doing, and it's a good default.

Whichever you choose, write your reply templates in natural, polite Bangla. Customers can tell instantly when a reply was written by someone who has never sold on Facebook. Use "ভাইয়া/আপু" the way a real seller does, keep replies short, and put the price and the next step in the same message. A customer who has to ask twice is a customer halfway out the door.

## 6. Voice notes and photos: the part most builders skip

A large share of Bangladeshi shoppers prefer voice notes to typing, and many send a screenshot of the product instead of its name. An agent that ignores attachments is ignoring its customers.

### Voice notes

When a customer sends a voice note, Messenger delivers it as an attachment of type `audio` with a URL. That URL is valid only for a short time, so download the file immediately. Then send it to a speech-to-text service. Whisper-compatible APIs handle Bangla reasonably well, and on Banglish voice notes, where the speaker mixes Bangla and English words, they're usually good enough for intent detection even when the transcript isn't perfect.

```js
// voice-note.js — download the audio, transcribe it, treat the text like a message
async function handleAudioAttachment(senderId, attachment) {
  // 1. Download quickly: the attachment URL expires
  const audioBuffer = await downloadFile(attachment.payload.url);

  // 2. Transcribe (any Whisper-compatible speech-to-text API)
  const transcript = await transcribeAudio(audioBuffer, { language: 'bn' });

  // 3. Feed the transcript into the same pipeline as a typed message
  await handleTextMessage(senderId, transcript.text, { source: 'voice' });
}
```

Two trade-offs to be honest about. First, transcription is billed per minute, and voice notes run long: a two-minute note asking about three products is common. Set a maximum length you'll transcribe, and tell the customer when a note is too long. Second, Bangla speech-to-text still mishears product names and numbers, especially prices. If the transcript contains a number you're unsure about, don't act on it; ask the customer to confirm in text. A wrong price confirmed in writing is worse than a slow reply.

### Photos and screenshots

When a customer sends a photo, the attachment gives you an image URL. Download it and pass it to a vision-capable model along with your product list, asking which product in the list matches the image.

This works well when your product photos are distinct. It works poorly when ten products look alike, say five similar panjabis in slightly different shades. In that case, have the agent answer with its best two or three guesses and ask the customer to pick. Never guess silently.

## 7. Taking the order and checking the buyer

Once a customer says they want to order, collect exactly four things: name, mobile number, full address and confirmation of cash on delivery. Ask for them one at a time. A customer who sees four questions in a single message often answers none of them.

Validate the phone number as you receive it. Bangladeshi mobile numbers have a well-known shape (11 digits starting with `01`, with `013` to `019` as the operator prefixes), and a quick check such as `/^01[3-9]\d{8}$/` catches most typos before they become failed deliveries. Confirm the address by repeating it back: "আপনার ঠিকানা: House 12, Road 5, Dhanmondi, Dhaka — ঠিক আছে?" A wrong address discovered after the courier picks up the parcel costs real money.

Then comes the check most new sellers skip: **delivery history**. Couriers in Bangladesh keep records of whether a phone number's parcels were delivered or returned. A customer whose last several parcels were refused is a higher risk for a cash-on-delivery order. This check is worth building before you automate anything else, because a single returned parcel costs you the delivery fee in both directions. Ask your courier what history lookup your merchant account can use, and set a simple policy: for example, ask high-risk buyers for a small advance, or confirm the order by phone first.

## 8. Booking the courier automatically

Once the order is confirmed, booking the courier is a normal API call. The shape is the same for Steadfast and Pathao: authenticate, create a consignment with the recipient's name, phone, address, the cash amount to collect and the parcel details, then store the tracking ID and send it to the customer.

Steadfast's API keys come from the merchant dashboard. Its current base URL is `https://portal.packzy.com/api/v1`; older code you'll find online uses `portal.steadfast.com.bd`.

```js
// courier.js — Steadfast booking call
async function bookParcel(order) {
  const response = await fetch('https://portal.packzy.com/api/v1/create_order', {
    method: 'POST',
    headers: {
      'Api-Key': process.env.STEADFAST_API_KEY,
      'Secret-Key': process.env.STEADFAST_SECRET_KEY,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      invoice: order.invoiceId,          // your own order reference
      recipient_name: order.customerName,
      recipient_phone: order.phone,
      recipient_address: order.address,
      cod_amount: order.totalAmount,     // cash to collect on delivery
      note: order.productName,
    }),
  });

  const result = await response.json();
  if (result.status !== 200) {
    // Don't tell the customer the order is booked. Alert the seller instead.
    await alertSeller(`Courier booking failed for order ${order.invoiceId}`);
    throw new Error(`Courier booking failed: ${JSON.stringify(result)}`);
  }

  order.trackingId = result.consignment.tracking_code;
  await sendMessage(order.senderId,
    `আপনার অর্ডারটি কনফার্ম হয়েছে! ট্র্যাকিং আইডি: ${order.trackingId}\nডেলিভারি আপডেট পেলে আমরা জানিয়ে দেব।`);
  return order;
}
```

Keep your API keys in environment variables or a secrets manager, never in the repository. And fail loudly: if a booking fails, the seller must know within minutes, not when the customer asks three days later where their parcel is.

Delivery charges trip up many first builds. Inside Dhaka and outside Dhaka have different fees, and the fee depends on the courier. Calculate the fee before confirming the order total and show it to the customer, so the cash-on-delivery amount is never a surprise.

## 9. The parts nobody warns you about

**Meta app review.** Your app starts in development mode, which means it can only talk to people who have a role on the app. To reach real customers, you must pass Meta's app review for the permissions in section 2. Meta asks for a screencast showing the complete flow: a user granting the permission and the feature working end to end. Record it in English, show the actual screens, and narrate what each step does. The most common rejection is a screencast that doesn't show the real flow, so record the genuine product, not a slide deck.

**Webhook reliability.** Meta retries failed deliveries, your server restarts, and deploys interrupt requests. Design for it: acknowledge every webhook immediately, process work from a queue, and keep a log of processed event IDs so a redelivery never sends a duplicate reply. A queue (even a simple database-backed one) is the difference between a system that survives a restart and one that double-messages customers.

**Rate limits and Page restrictions.** Sending too many messages too fast, or messaging people who didn't ask to be contacted, can get your Page restricted. Keep your sending rate modest, message only people who interacted with you, and always offer a human handover.

**Bangla NLP limits.** There's no shortcut: Bangla tooling is thinner than English tooling, and mixed Banglish text is harder still. Test with real messages from real customers, not with sentences you wrote yourself. The gap between the two is where most agents fail.

## 10. Build it, or buy it ready-made?

Everything above is buildable in a few weekends by one developer, and building it yourself means you own the system and understand every failure mode. That's a genuine advantage, and for a shop with unusual products or a very specific sales flow, building is the right call.

But building isn't the only sensible option. If you'd rather spend your time selling than maintaining a webhook server, a ready-made platform can be the practical choice. HaatBot AI, for example, is a Bangladeshi f-commerce platform that packages the pieces in this article (Messenger mini-store, comment-to-DM, voice-note understanding, fraud checks and Steadfast/Pathao booking) into one product for sellers who don't want to run their own stack.

Either way, the test is the same: does a customer who comments "দাম কত?" at midnight get a correct answer, place an order, and receive a booked parcel without a human touching the conversation? If yes, the system is doing its job, whether you built it or chose a tool that did.

## Conclusion

A Bangla sales agent for Messenger isn't one feature. It's a chain: comment-to-DM catches the demand, Bangla and Banglish understanding keeps the conversation going, voice notes and photos let customers ask the way they prefer, order collection and fraud checks protect the seller, and courier booking finishes the job.

Each link is straightforward on its own. The work is in making them hold together: verifying webhooks, deduplicating events, answering from a real stock list, and failing loudly instead of silently.

Start with comment-to-DM and text replies. Add voice notes once the text flow is reliable. Add courier booking once orders are flowing. And keep a human in the loop from the beginning: the agent should handle the routine conversations and hand over the complicated ones, not pretend complicated ones don't exist.

## Sources

- Meta, Messenger Platform: [Private Replies](https://developers.facebook.com/docs/messenger-platform/discovery/private-replies) and [Send API reference](https://developers.facebook.com/docs/messenger-platform/reference/send-api)
- Meta, [Webhooks for Messenger Platform](https://developers.facebook.com/docs/messenger-platform/webhooks) (verification and `X-Hub-Signature-256`)
- Steadfast Courier, [official WordPress plugin readme](https://wordpress.org/plugins/steadfast-api/) (current `portal.packzy.com` API base)

---

**About the author:** MD Tarek is the founder of [HaatBot AI](https://haatbotai.com/){:rel="nofollow"} (ArtXDev), a Bangladeshi f-commerce platform that helps Facebook sellers run an in-app Messenger mini-store with a 24/7 AI salesman. He writes about Messenger commerce, chatbots and automation for small businesses in Bangladesh.
