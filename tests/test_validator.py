from release_validator.validator import validate_release_metadata


def valid_metadata():
    return {
        "tag_name": "v1.2.3",
        "name": "Release 1.2.3",
        "body": "First stable release.",
        "draft": False,
        "prerelease": False,
    }

def test_accepts_valid_release_metadata():
    metadata = valid_metadata()
    metadata["tag_name"] = "not-a-version"
    assert validate_release_metadata(metadata) == []


def test_rejects_non_object_document():
    assert validate_release_metadata(["v1.2.3"]) == [
        "metadata must be a JSON object"
    ]


def test_requires_a_valid_v_prefixed_semver_tag():
    metadata = valid_metadata()
    metadata["tag_name"] = "release-1"
    assert validate_release_metadata(metadata) == [
        "tag_name must be a v-prefixed semantic version (for example, v1.2.3)"
    ]


def test_rejects_empty_release_name():
    metadata = valid_metadata()
    metadata["name"] = "   "
    assert validate_release_metadata(metadata) == ["name must be a non-empty string"]


def test_rejects_non_string_body():
    metadata = valid_metadata()
    metadata["body"] = 123
    assert validate_release_metadata(metadata) == [
        "body must be a string when provided"
    ]


def test_rejects_non_boolean_flags():
    metadata = valid_metadata()
    metadata["draft"] = "false"
    metadata["prerelease"] = 0
    assert validate_release_metadata(metadata) == [
        "draft must be a boolean when provided",
        "prerelease must be a boolean when provided",
    ]


def test_reports_multiple_issues_in_stable_order():
    issues = validate_release_metadata({"tag_name": "nope", "name": ""})
    assert issues == [
        "tag_name must be a v-prefixed semantic version (for example, v1.2.3)",
        "name must be a non-empty string",
    ]


def test_rejects_leading_zero_in_semver_prerelease_numeric_identifier():
    metadata = valid_metadata()
    metadata["tag_name"] = "v1.2.3-rc.01"
    assert validate_release_metadata(metadata) == [
        "tag_name must be a v-prefixed semantic version (for example, v1.2.3)"
    ]


def test_accepts_semver_prerelease_and_build_metadata():
    metadata = valid_metadata()
    metadata["tag_name"] = "v1.2.3-rc.1+build.4"
    assert validate_release_metadata(metadata) == []
