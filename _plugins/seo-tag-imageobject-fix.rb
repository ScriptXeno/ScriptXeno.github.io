# frozen_string_literal: true
#
# Normalises jekyll-seo-tag's JSON-LD after render (the gem can't be configured for these):
#   - "imageObject" -> "ImageObject" (upstream bug), and drops leaked alt/lqip/path_sm keys
#   - homepage WebSite.name was the author's name (from social.name) -> the brand "ScriptXeno"
#   - tab pages were typed WebSite with a build-time datePublished -> AboutPage / WebPage
#   - publisher Organization named for the site, with logo and the ScriptXeno GitHub org
#   - post author gets sameAs from _data/authors.yml, linking it to the /about/ Person
#   - posts get keywords (tags), wordCount, inLanguage
require 'json'

SITE_URL  = 'https://scriptxeno.github.io'
SITE_NAME = 'ScriptXeno'
LOGO_URL  = "#{SITE_URL}/assets/logo/logo.png"
ORG_SAMEAS = ['https://github.com/ScriptXeno'].freeze

Jekyll::Hooks.register [:pages, :posts, :tabs], :post_render do |doc|
  next unless doc.output.include?('application/ld+json')

  authors = doc.site.data['authors'] || {}
  author  = authors[doc.data['author']] || authors.values.first || {}
  is_home = doc.url == '/'

  doc.output = doc.output.gsub(%r{(<script type="application/ld\+json">)(.*?)(</script>)}m) do
    pre, body, post = Regexp.last_match(1), Regexp.last_match(2), Regexp.last_match(3)
    begin
      j = JSON.parse(body)
    rescue JSON::ParserError
      next "#{pre}#{body}#{post}"
    end
    next "#{pre}#{body}#{post}" unless %w[WebSite BlogPosting].include?(j['@type'])

    if j['image'].is_a?(Hash)
      j['image'] = { '@type' => 'ImageObject',
                     'url' => j['image']['url'].to_s.sub('//ScriptXeno.', '//scriptxeno.') }
    end
    if j.key?('publisher')
      j['publisher'] = { '@type' => 'Organization', 'name' => SITE_NAME, 'url' => "#{SITE_URL}/",
                         'logo' => { '@type' => 'ImageObject', 'url' => LOGO_URL },
                         'sameAs' => ORG_SAMEAS }
    end
    j['author']['sameAs'] = author['sameAs'] if j['author'].is_a?(Hash) && author['sameAs']

    if j['@type'] == 'WebSite'
      if is_home
        j['name'] = SITE_NAME
        j.delete('headline')
      else
        j['@type'] = doc.url == '/about/' ? 'AboutPage' : 'WebPage'
        j.delete('datePublished') # tabs have no date; seo-tag falls back to build time
      end
    else
      tags = Array(doc.data['tags'])
      j['keywords']   = tags.join(', ') unless tags.empty?
      j['wordCount']  = doc.content.to_s.gsub(/<[^>]+>/, ' ').split.size
      j['inLanguage'] = 'en'
    end
    "#{pre}#{JSON.generate(j)}#{post}"
  end
end
