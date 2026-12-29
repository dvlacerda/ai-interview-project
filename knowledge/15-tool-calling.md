# Tool calling
Source: IBM Technology, [What is Tool Calling? Connecting LLMs to Your Data](https://www.youtube.com/watch?v=h8gMhXYAv1k)

## Key ideas
- Tool calling connects an LLM to live data and actions such as APIs, databases or code. (0:00, 1:20)
- The application sends the message and a list of tool definitions. The LLM recommends a tool and its input. The application runs the tool and returns the result. The LLM then answers or asks for another tool. (0:20)
- A tool definition has a name, a description of what it does and when to use it, and the input parameters. (1:08)
- In traditional tool calling the application executes the call. The LLM does not run it itself. (0:40)
- Risk: the model may invent or misform a call. (2:30)
- In embedded tool calling a library between the application and the LLM holds the definitions, runs the tools and retries. (3:00)
- Beyond the video: it says that the embedded approach stops hallucination. More precisely, it reduces failed calls; the model can still pick the wrong tool or misread a result.

## Questions
### B1 | What is tool calling, and why does an LLM need it?
- Expect: letting the model request external functions; it has no live data and cannot act by itself.
- Watch for: "the LLM already knows today's data".
### I1 | In traditional tool calling, who actually runs the tool?
- Expect: the client application; the LLM only proposes the tool and its parameters, then interprets the result.
- Watch for: "the LLM runs it".
### I2 | What should a good tool definition contain?
- Expect: name, description including when to use it, and input parameters.
- Watch for: leaving out the description, which guides the choice.
### A1 | An assistant can call a tool that pays supplier invoices. Which controls would you add?
- Expect: check the parameters by code, limit amounts and permissions, require approval, log each call.
- Watch for: trusting the model because it "understands" the invoice.
