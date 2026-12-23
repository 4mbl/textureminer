import pytest

from textureminer import Edition, EditionType, VersionType


@pytest.mark.parametrize(
    'version, version_type',
    [
        ('v1.21.0.20-preview', None),
        ('v1.21.0.20-preview', VersionType.EXPERIMENTAL),
        ('v1.21.0.3', None),
        ('v1.21.0.3', VersionType.STABLE),
        ('v1.26.0.23-preview', None),
        ('v1.26.0.23-preview', VersionType.EXPERIMENTAL),
        ('v1.26.0.2', None),
        ('v1.26.0.2', VersionType.STABLE),
    ],
)
def test_validate_bedrock_valid(version: str, version_type: VersionType) -> None:
    assert (
        Edition.validate_version(version, edition=EditionType.BEDROCK, version_type=version_type)
        == True
    )


@pytest.mark.parametrize(
    'version, version_type',
    [
        # legacy format / snapshot
        ('24w21a', None),
        ('24w21a', VersionType.EXPERIMENTAL),
        ('24w21b', None),
        ('24w21b', VersionType.EXPERIMENTAL),
        # legacy format / pre-release
        ('1.21-pre1', None),
        ('1.21-pre1', VersionType.EXPERIMENTAL),
        ('1.13-pre10', None),
        ('1.13-pre10', VersionType.EXPERIMENTAL),
        # legacy format / release candidate
        ('1.21-rc1', None),
        ('1.21-rc1', VersionType.EXPERIMENTAL),
        # legacy format / stable release
        ('1.21', None),
        ('1.21', VersionType.STABLE),
        # lagacy format / sub-update / pre-release
        ('1.21.2-pre2', None),
        ('1.21.2-pre2', VersionType.EXPERIMENTAL),
        # legacy format / sub-update / release candidate
        ('1.21.2-rc2', None),
        ('1.21.2-rc2', VersionType.EXPERIMENTAL),
        # annual format / snapshot
        ('26.1-snapshot-1', None),
        ('26.1-snapshot-1', VersionType.EXPERIMENTAL),
        # annual format / pre-release
        ('26.1-pre-1', None),
        ('26.1-pre-1', VersionType.EXPERIMENTAL),
        ('26.4-pre-10', None),  # Future-proof (fake)
        ('26.4-pre-10', VersionType.EXPERIMENTAL),  # Future-proof (fake)
        # annual format / release candidate
        ('26.1-rc-1', None),
        ('26.1-rc-1', VersionType.EXPERIMENTAL),
        # annual format / stable release
        ('26.1', None),
        ('26.1', VersionType.STABLE),
        # annual format / patch / pre-release
        ('26.4.1-pre-10', None),  # Future-proof (fake)
        ('26.4.1-pre-10', VersionType.EXPERIMENTAL),  # Future-proof (fake)
        # annual format / patch / release candidate
        ('26.4.1-rc-4', None),
        ('26.4.1-rc-4', VersionType.EXPERIMENTAL),
        ('26.4.1-rc-10', None),  # Future-proof (fake)
        ('26.4.1-rc-10', VersionType.EXPERIMENTAL),  # Future-proof (fake)
        # annual format / patch / stable release
        ('26.1.1', None),
        ('26.1.1', VersionType.STABLE),
    ],
)
def test_validate_java_valid(version: str, version_type: VersionType) -> None:
    assert (
        Edition.validate_version(version, edition=EditionType.JAVA, version_type=version_type)
        == True
    )


@pytest.mark.parametrize(
    'version, version_type',
    [
        ('invalid.foo', None),
        ('invalid.foo', VersionType.EXPERIMENTAL),
        ('invalid.foo', VersionType.STABLE),
    ],
)
def test_validate_bedrock_invalid(version: str, version_type: VersionType) -> None:
    assert (
        Edition.validate_version(version, edition=EditionType.BEDROCK, version_type=version_type)
        == False
    )


@pytest.mark.parametrize(
    'version, version_type',
    [
        ('invalid.foo', None),
        ('invalid.foo', VersionType.EXPERIMENTAL),
        ('invalid.foo', VersionType.STABLE),
        ('26.4.1-rc-', VersionType.EXPERIMENTAL),
        ('26.4.1-pre-', VersionType.EXPERIMENTAL),
    ],
)
def test_validate_java_invalid(version: str, version_type: VersionType) -> None:
    assert (
        Edition.validate_version(version, edition=EditionType.JAVA, version_type=version_type)
        == False
    )
