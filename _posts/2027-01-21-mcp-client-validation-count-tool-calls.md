---
title: "Did the MCP Client Actually Send That Call?"
seo_title: "Test MCP Client-Side Validation by Counting tools/call Requests"
description: "A test that goes red when MCP client validation moves past dispatch: count tools/call at the client, validate against the server's inputSchema, and run negative and positive controls."
author: viorel
guest: true
date: 2027-01-21 09:00:00 +0530
categories: [AI Agents, Developer Platforms]
tags: [MCP, model context protocol, python, testing, json, json schema, ai agents, regression testing]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-21-mcp-client-validation-count-tool-calls-images@main/2027-01-21-mcp-client-validation-count-tool-calls.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-21-mcp-client-validation-count-tool-calls-images@main/thumb-800w.webp
  alt: "A two-lane ticket barrier: the call {\"a\": 2} is stopped at a red gate, the call {\"a\": 2, \"b\": 3} passes a green one, and a counter above reads 0001 tools/call sent"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
I left one number out of an addition and got an error about a missing argument. Then I removed a few lines of client code, ran the same request again and got another error about the same missing number. A dashboard counting failed operations would show two failures. The server saw only one of them.

> *Guest post by Viorel Ciprian Brisc, CEO of LiMiT, who works on Bitpont. ScriptXeno re-ran both files with the pinned versions on 20 December 2026 and got the same output line for line; edited for house style only.*

> **In short:** an error message does not prove your MCP client blocked a bad call. Count `tools/call` requests where they leave the client, validate arguments against the `inputSchema` the server actually published, and pair the failing input with a passing one, so the test goes red if validation ever moves past dispatch.
{: .prompt-tip }

That difference matters when a team tells you its Model Context Protocol (MCP) client catches malformed calls before they leave the process. A test that passes whenever it sees an error can stay green after someone removes the very check it was meant to protect.

I wanted a test that would go red. I used a local server with one tool, counted attempts to send `tools/call` and checked the count immediately after each input. You can run the whole experiment in two files without an API key, a model or a network service.

## The question the counter can answer

The client has work to do before it can check any arguments. It opens a session, negotiates a protocol version and asks which tools the server offers. All of that produces traffic. Counting every message on the connection would give us a nonzero result before we even tried the bad input.

Instead, I counted each time a request with the method `tools/call` entered the Python SDK's `send_request` method on my session. That gives the test a precise question: did this session try to dispatch a tool call?

A zero answers that question for the code path under test. A one needs interpretation. I increment the counter before handing the request to the SDK, so a connection failure could leave me with one attempt and no reply. For the successful case I also check the value the server returns.

## Set up the experiment

I ran the test on 20 December 2026.

| Component | Version |
| --- | --- |
| Python | 3.12.16 |
| MCP Python SDK, client and server | 1.29.0 |
| jsonschema | 4.26.0 |
| referencing | 0.37.0 |
| Operating system | Debian GNU/Linux 13.7 (trixie) |

In a clean directory, use Python 3.12 to create an environment and install the three direct dependencies.

```bash
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install mcp==1.29.0 jsonschema==4.26.0 referencing==0.37.0
```

Save the following as `server.py`. FastMCP comes with the MCP SDK. The two integer parameters give it enough information to describe the input. Leaving out either number is a straightforward mistake we can reproduce.

```python
from mcp.server.fastmcp import FastMCP

server = FastMCP("add-lab", log_level="WARNING")

@server.tool()
def add(a: int, b: int) -> int:
    return a + b

if __name__ == "__main__":
    server.run(transport="stdio")
```

## Put the counter where the call leaves the client

Save the next block alongside the server as `client.py`. It starts the server as a child process using the same interpreter as the client. The two processes communicate over standard input and output.

```python
import asyncio
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError
from referencing import Registry
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

class CountedSession(ClientSession):
    calls = 0

    async def send_request(self, request, *args, **kwargs):
        message = request.root
        if message.method == "initialize":
            client = message.params.clientInfo
            print(f"Client = {client.name} {client.version}")
        elif message.method == "tools/call":
            self.calls += 1
        return await super().send_request(request, *args, **kwargs)

class Guard:
    def __init__(self, tool):
        schema = getattr(tool, "inputSchema", None)
        if not isinstance(schema, dict) or schema.get("type") != "object":
            raise ValueError("Missing or unusable inputSchema")
        dialect = Draft202012Validator.META_SCHEMA["$id"]
        if schema.get("$schema", dialect) != dialect:
            raise ValueError("Unsupported schema dialect")
        Draft202012Validator.check_schema(schema)
        self.validator = Draft202012Validator(schema, registry=Registry())
        self.name = tool.name

    async def call(self, session, arguments):
        try:
            self.validator.validate(arguments)
        except ValidationError as error:
            print(f"Blocked locally | {error.message}")
            return None
        return await session.call_tool(self.name, arguments)

async def main():
    server = Path(__file__).with_name("server.py")
    params = StdioServerParameters(command=sys.executable, args=[str(server)])
    async with stdio_client(params) as (read, write):
        async with CountedSession(read, write) as session:
            hello = await session.initialize()
            info = hello.serverInfo
            print(f"Server = {info.name} {info.version}")
            print(f"Protocol = {hello.protocolVersion}")
            page = await session.list_tools()
            [tool] = [t for t in page.tools if t.name == "add"]
            print(json.dumps(tool.inputSchema, separators=(",", ":")))
            guard = Guard(tool)
            assert session.calls == 0

            bad = await guard.call(session, {"a": 2})
            print(f"tools/call requests = {session.calls}")
            assert bad is None and session.calls == 0

            good = await guard.call(session, {"a": 2, "b": 3})
            assert good is not None and not good.isError
            value = good.content[0].text
            print(f"Result = {value} | tools/call requests = {session.calls}")
            assert value == "5" and session.calls == 1

if __name__ == "__main__":
    asyncio.run(main())
```

Run `python client.py` from the directory containing both files. Use the normal Python interpreter settings so the assertions run. Here is my standard output.

```text
Client = mcp 0.1.0
Server = add-lab 1.29.0
Protocol = 2025-11-25
{"properties":{"a":{"title":"A","type":"integer"},"b":{"title":"B","type":"integer"}},"required":["a","b"],"title":"addArguments","type":"object"}
Blocked locally | 'b' is a required property
tools/call requests = 0
Result = 5 | tools/call requests = 1
```
{: .nolineno .wrap-lines }

My environment also printed a Pydantic settings warning about the `lifespan` annotation on standard error. The process exited successfully and all the assertions passed.

## Read the contract the server gave you

The client identifies itself as `mcp 0.1.0` in the initialization request. I checked the installed package version separately: both processes used SDK 1.29.0. The client's advertised name and version, the server's advertised name and version, and the negotiated protocol date are three different pieces of evidence.

After initialization, `session.list_tools()` sends `tools/list`. In this small example the only page contains a single tool named `add`. The client prints its actual `inputSchema` and passes that same definition to the guard. If I had typed a second copy of the schema into the client, the test could keep passing long after the server changed.

Look at the `required` array. The entries under `properties` describe the types of `a` and `b` when they appear. The array is what makes both fields mandatory. You can see why a test that checks only the type of each supplied value would let `{"a": 2}` through.

The guard does two checks at different times. When it sees the tool, it checks that the schema describes an object and uses a dialect the example supports. It selects Draft 2020-12 when the schema omits `$schema`. Then `check_schema` checks the definition itself. Each time the caller supplies arguments, `validate` checks that particular object against the definition.

The empty registry keeps this example from fetching external schema references. If a necessary reference cannot be resolved, the exception stops the experiment. Only a validation error in the supplied arguments takes the path that prints `Blocked locally`.

## Make the test fail on purpose

The first input lacks `b`. The guard returns `None` and the counter stays at zero. Then the same session sends the complete pair. The counter rises to one and the server returns five.

Why bother adding two numbers once the missing argument has been caught? Imagine a spelling mistake in the counter, such as comparing the method with `tool/call`. It would quietly report zero for every request. The positive control catches that mistake. It also catches a guard that refuses every input.

There's one more check worth trying in this local lab. In a copy of `client.py`, replace the lines from `guard = Guard(tool)` through the final assertion in `main` with the following code. Keep the same indentation as the original guard assignment. This deliberately sends the incomplete pair straight to the harmless addition tool.

```python
reply = await session.call_tool("add", {"a": 2})
print(f"isError = {reply.isError} | tools/call requests = {session.calls}")
print(reply.content[0].text)
assert reply.isError and session.calls == 1
```

Run the edited copy in a fresh process. Here are the first two lines after the schema in my second run.

```text
isError = True | tools/call requests = 1
Error executing tool add: 1 validation error for addArguments
```

This time the client received a tool error. The server had to deal with the missing field. If I had checked only that the operation failed, this run could have passed for a successful demonstration of client validation. The extra request exposes the difference.

## When discovery and reality disagree

A real tool catalog can span several pages. Follow the cursors before deciding a tool is absent. If the definition is missing or malformed, stop and refresh discovery once. A typed client may reject a malformed listing before your guard ever gets to see it. Keep that failure separate from the case where a user omitted a field.

A schema can also be perfectly valid and still describe the wrong thing. Suppose the server starts requiring a unit of measurement but leaves the published schema unchanged. Your local check can pass and the server can reject the request. Save the tool name, protocol and server versions, the relevant schema fragment and a minimal example with private values removed. Give the maintainer enough to reproduce the mismatch. Guessing a unit could turn a useful rejection into an incorrect result.

Finally, be careful about the word "failed." A timeout after the counter advanced leaves the outcome open. For a tool with side effects, check the original operation's status before considering another attempt. The server still has to enforce its own input and permission checks.

The assertion I'd keep in the regression suite is the one immediately after the incomplete input. If a future edit moves validation past dispatch, that assertion fails even when the user still sees the same helpful error.

---

**About the author:** Viorel Ciprian Brisc is CEO of LiMiT and works on [Bitpont](https://www.bitpont.com/){:rel="nofollow"}.
