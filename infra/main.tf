# Sample infra — changes here REQUIRE codeowner (@aldisf-wego) approval.

resource "null_resource" "example" {
  triggers = {
    value = "hello"
  }
}
