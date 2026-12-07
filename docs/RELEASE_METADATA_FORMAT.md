# Release Metadata Format

The CLI accepts one UTF-8 JSON document. The top-level value must be an object.

| Field | Required | Type | Rule |
| --- | --- | --- | --- |
| `tag_name` | Yes | string | Must be a `v`-prefixed Semantic Version 2.0.0 tag, such as `v1.2.3` or `v1.2.3-rc.1+build.4`. |
| `name` | Yes | string | Must contain at least one non-whitespace character. |
| `body` | No | string | When present, must be a string. |
| `draft` | No | boolean | When present, must be `true` or `false`. |
| `prerelease` | No | boolean | When present, must be `true` or `false`. |

Unknown properties are ignored so the example can be extended without breaking the validator. The validator reports all recognized-field issues in a stable order.

## Example

```json
{
  "tag_name": "v1.2.3-rc.1+build.4",
  "name": "Release 1.2.3 RC 1",
  "body": "Candidate build for review.",
  "draft": false,
  "prerelease": true
}
```

## Exit codes

| Code | Meaning |
| ---: | --- |
| `0` | Metadata is valid. |
| `1` | JSON parsed, but metadata failed validation. |
| `2` | File could not be read, decoded as UTF-8, or parsed as JSON. |
