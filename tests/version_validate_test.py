import pytest

from textureminer import Edition, EditionType, VersionType


@pytest.mark.parametrize(
    'version, edition, version_type, expected',
    [
        ('v1.21.0.20-preview', EditionType.BEDROCK, None, True),
        ('v1.21.0.20-preview', EditionType.BEDROCK, VersionType.EXPERIMENTAL, True),
        ('v1.21.0.3', EditionType.BEDROCK, None, True),
        ('v1.21.0.3', EditionType.BEDROCK, VersionType.STABLE, True),
        ('v1.26.0.23-preview', EditionType.BEDROCK, None, True),
        ('v1.26.0.23-preview', EditionType.BEDROCK, VersionType.EXPERIMENTAL, True),
        ('v1.26.0.2', EditionType.BEDROCK, None, True),
        ('v1.26.0.2', EditionType.BEDROCK, VersionType.STABLE, True),
    ],
)
def test_validate_bedrock_valid(
    version: str, edition: EditionType, version_type: VersionType, expected: bool
) -> None:
    assert Edition.validate_version(version, edition=edition, version_type=version_type) == expected


@pytest.mark.parametrize(
    'version, edition, version_type, expected',
    [
        # legacy format / snapshot
        ('24w21a', EditionType.JAVA, None, True),
        ('24w21a', EditionType.JAVA, VersionType.EXPERIMENTAL, True),
        ('24w21b', EditionType.JAVA, None, True),
        ('24w21b', EditionType.JAVA, VersionType.EXPERIMENTAL, True),
        # legacy format / pre-release
        ('1.21-pre1', EditionType.JAVA, None, True),
        ('1.21-pre1', EditionType.JAVA, VersionType.EXPERIMENTAL, True),
        ('1.13-pre10', EditionType.JAVA, None, True),
        ('1.13-pre10', EditionType.JAVA, VersionType.EXPERIMENTAL, True),
        # legacy format / release candidate
        ('1.21-rc1', EditionType.JAVA, None, True),
        ('1.21-rc1', EditionType.JAVA, VersionType.EXPERIMENTAL, True),
        # legacy format / stable release
        ('1.21', EditionType.JAVA, None, True),
        ('1.21', EditionType.JAVA, VersionType.STABLE, True),
        # lagacy format / sub-update / pre-release
        ('1.21.2-pre2', EditionType.JAVA, None, True),
        ('1.21.2-pre2', EditionType.JAVA, VersionType.EXPERIMENTAL, True),
        # legacy format / sub-update / release candidate
        ('1.21.2-rc2', EditionType.JAVA, None, True),
        ('1.21.2-rc2', EditionType.JAVA, VersionType.EXPERIMENTAL, True),
        # annual format / snapshot
        ('26.1-snapshot-1', EditionType.JAVA, None, True),
        ('26.1-snapshot-1', EditionType.JAVA, VersionType.EXPERIMENTAL, True),
        # annual format / pre-release
        ('26.1-pre-1', EditionType.JAVA, None, True),
        ('26.1-pre-1', EditionType.JAVA, VersionType.EXPERIMENTAL, True),
        ('26.4-pre-10', EditionType.JAVA, None, True),  # Future-proof (fake)
        ('26.4-pre-10', EditionType.JAVA, VersionType.EXPERIMENTAL, True),  # Future-proof (fake)
        # annual format / release candidate
        ('26.1-rc-1', EditionType.JAVA, None, True),
        ('26.1-rc-1', EditionType.JAVA, VersionType.EXPERIMENTAL, True),
        # annual format / stable release
        ('26.1', EditionType.JAVA, None, True),
        ('26.1', EditionType.JAVA, VersionType.STABLE, True),
        # annual format / patch / pre-release
        ('26.4.1-pre-10', EditionType.JAVA, None, True),  # Future-proof (fake)
        ('26.4.1-pre-10', EditionType.JAVA, VersionType.EXPERIMENTAL, True),  # Future-proof (fake)
        # annual format / patch / release candidate
        ('26.4.1-rc-4', EditionType.JAVA, None, True),
        ('26.4.1-rc-4', EditionType.JAVA, VersionType.EXPERIMENTAL, True),
        ('26.4.1-rc-10', EditionType.JAVA, None, True),  # Future-proof (fake)
        ('26.4.1-rc-10', EditionType.JAVA, VersionType.EXPERIMENTAL, True),  # Future-proof (fake)
        # annual format / patch / stable release
        ('26.1.1', EditionType.JAVA, None, True),
        ('26.1.1', EditionType.JAVA, VersionType.STABLE, True),
    ],
)
def test_validate_java_valid(
    version: str, edition: EditionType, version_type: VersionType, expected: bool
) -> None:
    assert Edition.validate_version(version, edition=edition, version_type=version_type) == expected


@pytest.mark.parametrize(
    'version, edition, version_type, expected',
    [
        ('invalid.foo', EditionType.BEDROCK, None, False),
        ('invalid.foo', EditionType.BEDROCK, VersionType.EXPERIMENTAL, False),
        ('invalid.foo', EditionType.BEDROCK, VersionType.STABLE, False),
    ],
)
def test_validate_bedrock_invalid(
    version: str, edition: EditionType, version_type: VersionType, expected: bool
) -> None:
    assert Edition.validate_version(version, edition=edition, version_type=version_type) == expected


@pytest.mark.parametrize(
    'version, edition, version_type, expected',
    [
        ('invalid.foo', EditionType.JAVA, None, False),
        ('invalid.foo', EditionType.JAVA, VersionType.EXPERIMENTAL, False),
        ('invalid.foo', EditionType.JAVA, VersionType.STABLE, False),
        ('26.4.1-rc-', EditionType.JAVA, VersionType.EXPERIMENTAL, False),
        ('26.4.1-pre-', EditionType.JAVA, VersionType.EXPERIMENTAL, False),
    ],
)
def test_validate_java_invalid(
    version: str, edition: EditionType, version_type: VersionType, expected: bool
) -> None:
    assert Edition.validate_version(version, edition=edition, version_type=version_type) == expected
