-- Allow GitHub MCP to connect to the database
GRANT CONNECT ON DATABASE neondb
TO "github-mcp-read";

-- Allow access to the public schema
GRANT USAGE ON SCHEMA public
TO "github-mcp-read";