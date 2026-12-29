# MCP and APIs
Source: IBM Technology, [MCP vs API: Simplifying AI Agent Integration with External Data](https://www.youtube.com/watch?v=7j1t3UZA1TY)

## Key ideas
- An API is a set of rules for requesting information or services from another system. REST APIs use HTTP methods such as GET and POST. (5:40, 6:40)
- The Model Context Protocol (MCP) is an open standard introduced by Anthropic in late 2024. It standardises how AI applications connect to data and tools. (0:20)
- Analogy: MCP is like a USB-C port. The laptop is the host, the peripherals are MCP servers. (0:50)
- An MCP host runs clients that connect to servers. Servers offer tools (actions), resources (read-only data) and prompt templates. (1:50, 3:50)
- Dynamic discovery: a client can ask a server at runtime what it offers. With a typical REST API a developer must update the client when endpoints change. (10:00)
- Every MCP server follows the same protocol, whereas each API has its own endpoints, formats and authentication. (10:50)
- They are layers, not rivals. Many MCP servers are wrappers around existing APIs. (11:40)

## Questions
### B1 | What is an API? Give a business example.
- Expect: a defined way for one system to use another's data or functions, such as a web shop calling a payment service.
- Watch for: "an API is an AI model".
### I1 | What is MCP, and why is it compared to USB-C?
- Expect: an open standard for connecting AI applications to tools and data; one standard connection works with many servers.
- Watch for: "MCP is a language model".
### I2 | Name the three things that an MCP server can offer.
- Expect: tools, resources and prompt templates.
- Watch for: naming host, client and server, which are the roles in the architecture.
### A1 | Does MCP make APIs unnecessary?
- Expect: no; many MCP servers call APIs underneath; MCP adds a uniform, discoverable layer for AI.
- Watch for: "MCP replaces APIs".
