# MCP in this workflow

MCP (Model Context Protocol) is a standard way for an AI client to call tools exposed by an MCP server. It can connect an agent to tools or data; it does not create an agent team by itself and it does not automatically give a cloud session control of software on your PC.

Start with repository instructions and scripts. Add an MCP server only when it removes a real bottleneck, such as a supported engine, modeling-tool, asset-library, or Studio integration. Check which machine runs the server and which files it can access before relying on desktop control. Use the narrowest tool permissions and keep credentials in the agent's secret store or environment, never in Git.

For local agent sessions, test a local tool connection against the actual project. For cloud agent sessions, assume local desktop access is unavailable until a supported bridge is configured. A cloud session can still report through committed event files or a deliberately hosted, authenticated service.
