"""Unit tests for the registration validators.

These cover the pure validation rules (NISN, graduation year, file size,
file extension) with no database access.
"""
from datetime import datetime
from types import SimpleNamespace

from django.core.exceptions import ValidationError
from django.test import SimpleTestCase, override_settings

from apps.registration.validators import (
    validate_file_extension,
    validate_file_size,
    validate_graduation_year,
    validate_nisn,
)


class NisnValidatorTests(SimpleTestCase):
    def test_valid_nisn_passes(self):
        validate_nisn("0012345678")

    def test_non_digit_nisn_rejected(self):
        with self.assertRaises(ValidationError):
            validate_nisn("001234567a")

    def test_short_nisn_rejected(self):
        with self.assertRaises(ValidationError):
            validate_nisn("001234567")

    def test_long_nisn_rejected(self):
        with self.assertRaises(ValidationError):
            validate_nisn("00123456789")


class GraduationYearValidatorTests(SimpleTestCase):
    def test_current_year_passes(self):
        validate_graduation_year(datetime.now().year)

    def test_next_year_passes(self):
        validate_graduation_year(datetime.now().year + 1)

    def test_far_future_rejected(self):
        with self.assertRaises(ValidationError):
            validate_graduation_year(datetime.now().year + 2)

    def test_before_2000_rejected(self):
        with self.assertRaises(ValidationError):
            validate_graduation_year(1999)


@override_settings(MAX_UPLOAD_SIZE=1024, ALLOWED_DOCUMENT_TYPES=["pdf", "jpg"])
class FileValidatorTests(SimpleTestCase):
    def test_small_file_passes(self):
        validate_file_size(SimpleNamespace(size=512, name="ijazah.pdf"))

    def test_oversized_file_rejected(self):
        with self.assertRaises(ValidationError):
            validate_file_size(SimpleNamespace(size=2048, name="ijazah.pdf"))

    def test_allowed_extension_passes_case_insensitive(self):
        validate_file_extension(SimpleNamespace(size=1, name="IJAZAH.PDF"))

    def test_disallowed_extension_rejected(self):
        with self.assertRaises(ValidationError):
            validate_file_extension(SimpleNamespace(size=1, name="program.exe"))
