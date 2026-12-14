# Design Notes

## B2 — idempotency key

State exactly what key your `cost_tag_check.py` uses to decide a plan has already been
checked/reported on. Use the word "idempotency" in your explanation.

The idempotency key is the SHA-256 hash of the Terraform plan JSON file contents. The same unchanged plan generates the same hash, while any modification to the plan generates a different hash.

This ensures that repeated processing of the same plan can be identified and duplicate reporting can be avoided, provided the processed key is recorded and checked before reporting.


## B3 — MCP wrapper

Which MCP transport did you use, and why? What can your tool access, and how did you limit
that? What input does it read that you don't control, and how do you handle it?

I used the STDIO transport with the official MCP Python SDK (FastMCP). STDIO was selected because it enables local communication between the MCP client and server without exposing an additional HTTP endpoint or network port.

The MCP server exposes the `check_plan(path)` tool to validate Terraform plan JSON files and identify resources missing the required `landlord_account_id` tag.

Path traversal protection is implemented to prevent unauthorized access to files outside the permitted directory.

The tool receives untrusted file paths and Terraform plan JSON content from the caller. These inputs must be validated before processing to prevent unauthorized file access and handle invalid JSON safely.

The functional and path traversal security test cases passed successfully.

## Any other decision with a non-obvious alternative

- **Generic resource validation:** Instead of hardcoding AWS resource types, the cost-tag validation processes Terraform resource changes dynamically, allowing newly introduced resource types to be validated.

- **Least-privilege access:** Kubernetes RBAC permissions are restricted to reading the required ConfigMap rather than granting broader namespace-level permissions.

- **MCP integration:** The MCP wrapper reuses the existing cost-tag validation logic instead of duplicating the implementation, improving maintainability and consistency.

- **Security testing:** Both functional validation and path traversal security testing are included to verify the expected behaviour and access restrictions.
