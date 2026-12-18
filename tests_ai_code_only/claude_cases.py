import pytest

from validators import is_valid_email, password_strength


# ---------------------------------------------------------------------------
# is_valid_email
# ---------------------------------------------------------------------------

class TestIsValidEmailOrdinary:
    @pytest.mark.parametrize(
        "email",
        [
            "user@example.com",
            "first.last@example.org",
            "user+tag@example.co.uk",
            "a@b",
            "USER@EXAMPLE.COM",
        ],
    )
    def test_valid_emails(self, email):
        assert is_valid_email(email) is True

    @pytest.mark.parametrize(
        "email",
        [
            "userexample.com",
            "plainstring",
            "no-at-sign.org",
        ],
    )
    def test_missing_at_sign_is_invalid(self, email):
        assert is_valid_email(email) is False

    @pytest.mark.parametrize(
        "email",
        [
            "user@test.com",
            "someone@test.com",
            "a@test.com",
        ],
    )
    def test_test_com_domain_is_invalid(self, email):
        assert is_valid_email(email) is False


class TestIsValidEmailEdgeCases:
    def test_empty_string_is_invalid(self):
        assert is_valid_email("") is False

    def test_only_at_sign_is_valid(self):
        # Implementation only checks for presence of "@" and the suffix rule.
        assert is_valid_email("@") is True

    def test_at_sign_with_no_local_part_is_valid(self):
        assert is_valid_email("@example.com") is True

    def test_at_sign_with_no_domain_is_valid(self):
        assert is_valid_email("user@") is True

    def test_multiple_at_signs_are_valid(self):
        assert is_valid_email("a@b@c.com") is True

    def test_whitespace_with_at_sign_is_valid(self):
        assert is_valid_email(" user@example.com ") is True

    def test_whitespace_only_is_invalid(self):
        assert is_valid_email("   ") is False

    def test_bare_test_com_suffix_without_local_part_is_invalid(self):
        assert is_valid_email("@test.com") is False

    def test_multiple_at_signs_ending_in_test_com_is_invalid(self):
        assert is_valid_email("a@b@test.com") is False

    def test_test_com_check_is_case_sensitive(self):
        assert is_valid_email("user@TEST.COM") is True
        assert is_valid_email("user@Test.com") is True

    def test_subdomain_of_test_com_is_valid(self):
        # "@sub.test.com" does not end with "@test.com".
        assert is_valid_email("user@sub.test.com") is True

    def test_domain_merely_containing_test_com_is_valid(self):
        assert is_valid_email("user@test.com.au") is True
        assert is_valid_email("user@mytest.com") is True

    def test_test_com_in_local_part_is_valid(self):
        assert is_valid_email("test.com@example.com") is True

    def test_trailing_whitespace_after_test_com_bypasses_suffix_rule(self):
        assert is_valid_email("user@test.com ") is True

    def test_trailing_newline_after_test_com_bypasses_suffix_rule(self):
        assert is_valid_email("user@test.com\n") is True

    def test_unicode_email_is_valid(self):
        assert is_valid_email("üser@exämple.com") is True


class TestIsValidEmailTypes:
    def test_returns_bool_true(self):
        assert isinstance(is_valid_email("a@b.com"), bool)

    def test_returns_bool_false(self):
        assert isinstance(is_valid_email("nope"), bool)

    def test_none_raises_type_error(self):
        with pytest.raises(TypeError):
            is_valid_email(None)

    def test_integer_raises_type_error(self):
        with pytest.raises(TypeError):
            is_valid_email(12345)

    def test_list_containing_at_sign_then_endswith_raises(self):
        # "@" in ["@"] is True, so execution reaches .endswith, which lists lack.
        with pytest.raises(AttributeError):
            is_valid_email(["@"])

    def test_bytes_raises_type_error(self):
        # "@" in b"..." raises TypeError (str in bytes).
        with pytest.raises(TypeError):
            is_valid_email(b"user@example.com")


# ---------------------------------------------------------------------------
# password_strength
# ---------------------------------------------------------------------------

class TestPasswordStrengthOrdinary:
    @pytest.mark.parametrize(
        "pw",
        ["abc", "a1", "12345", "Pass1", "short"],
    )
    def test_short_passwords_are_weak(self, pw):
        assert password_strength(pw) == "weak"

    @pytest.mark.parametrize(
        "pw",
        ["password", "PASSWORD", "abcdefghijkl", "LongPasswordHere"],
    )
    def test_long_alpha_only_is_medium(self, pw):
        assert password_strength(pw) == "medium"

    @pytest.mark.parametrize(
        "pw",
        ["12345678", "0000000000", "9876543210123"],
    )
    def test_long_digits_only_is_medium(self, pw):
        assert password_strength(pw) == "medium"

    @pytest.mark.parametrize(
        "pw",
        ["password1", "Passw0rd", "abcd1234", "1234abcd", "a1234567", "1234567a"],
    )
    def test_long_alpha_and_digit_is_strong(self, pw):
        assert password_strength(pw) == "strong"


class TestPasswordStrengthBoundaries:
    def test_length_zero_is_weak(self):
        assert password_strength("") == "weak"

    def test_length_seven_is_weak(self):
        assert password_strength("abc1234") == "weak"

    def test_length_eight_alpha_digit_is_strong(self):
        assert password_strength("abcd1234") == "strong"

    def test_length_eight_alpha_only_is_medium(self):
        assert password_strength("abcdefgh") == "medium"

    def test_length_eight_digits_only_is_medium(self):
        assert password_strength("12345678") == "medium"

    def test_length_nine_alpha_digit_is_strong(self):
        assert password_strength("abcdefgh1") == "strong"

    def test_seven_chars_all_digits_is_weak(self):
        assert password_strength("1234567") == "weak"

    def test_seven_chars_all_alpha_is_weak(self):
        assert password_strength("abcdefg") == "weak"

    def test_weak_short_circuits_regardless_of_content(self):
        assert password_strength("aA1!@#$") == "weak"


class TestPasswordStrengthEdgeCases:
    def test_eight_spaces_is_medium(self):
        # No digit, no alpha, but long enough.
        assert password_strength(" " * 8) == "medium"

    def test_eight_symbols_is_medium(self):
        assert password_strength("!@#$%^&*") == "medium"

    def test_symbols_and_digits_without_alpha_is_medium(self):
        assert password_strength("!@#$1234") == "medium"

    def test_symbols_and_alpha_without_digit_is_medium(self):
        assert password_strength("!@#$abcd") == "medium"

    def test_symbols_alpha_and_digits_is_strong(self):
        assert password_strength("!@#a1$%^") == "strong"

    def test_whitespace_counts_toward_length(self):
        assert password_strength("a1      ") == "strong"

    def test_unicode_letters_count_as_alpha(self):
        assert password_strength("пароль12") == "strong"

    def test_unicode_letters_only_is_medium(self):
        assert password_strength("пароляяя") == "medium"

    def test_non_ascii_digits_count_as_digits(self):
        # Arabic-Indic digits satisfy str.isdigit().
        assert password_strength("abcd" + "\u0661\u0662\u0663\u0664") == "strong"

    def test_superscript_digits_count_as_digits(self):
        # "²" is True for str.isdigit() but not str.isdecimal().
        assert password_strength("abcdefg²") == "strong"

    def test_non_ascii_digits_only_is_medium(self):
        assert password_strength("\u0661" * 8) == "medium"

    def test_cjk_characters_count_as_alpha(self):
        assert password_strength("日本語日本語日1") == "strong"

    def test_surrogate_pair_emoji_length_counts_code_points(self):
        # 8 emoji code points: long enough, but neither alpha nor digit.
        assert password_strength("😀" * 8) == "medium"

    def test_seven_emoji_is_weak(self):
        assert password_strength("😀" * 7) == "weak"

    def test_very_long_password(self):
        assert password_strength("a" * 10_000 + "1") == "strong"
        assert password_strength("a" * 10_000) == "medium"

    def test_digit_at_end_only(self):
        assert password_strength("aaaaaaa1") == "strong"

    def test_digit_at_start_only(self):
        assert password_strength("1aaaaaaa") == "strong"

    def test_newline_and_tab_count_toward_length(self):
        assert password_strength("a\t\n\r1\x0b\x0c ") == "strong"


class TestPasswordStrengthReturnValues:
    @pytest.mark.parametrize(
        "pw",
        ["", "a", "abcdefg", "abc1234", "!@#$%^&"],
    )
    def test_return_is_one_of_expected_strings(self, pw):
        assert password_strength(pw) in {"weak", "medium", "strong"}

    def test_return_type_is_str(self):
        assert isinstance(password_strength("abcd1234"), str)
        assert isinstance(password_strength("abcdefgh"), str)
        assert isinstance(password_strength("abc"), str)

    def test_is_deterministic(self):
        assert password_strength("abcd1234") == password_strength("abcd1234")

    def test_does_not_strip_input(self):
        # Leading/trailing spaces count toward the length of 8.
        assert password_strength("  abc1  ") == "strong"
        assert password_strength("abc1") == "weak"


class TestPasswordStrengthTypes:
    def test_none_raises_type_error(self):
        with pytest.raises(TypeError):
            password_strength(None)

    def test_integer_raises_type_error(self):
        with pytest.raises(TypeError):
            password_strength(12345678)

    def test_short_list_is_weak(self):
        # len() works on lists; short ones return "weak" before any str methods.
        assert password_strength([1, 2, 3]) == "weak"

    def test_long_list_of_digit_strings_is_strong_or_medium_by_content(self):
        # Iterating a list yields its items; items are single-char strings here.
        pw = list("abcd1234")
        assert password_strength(pw) == "strong"

    def test_long_list_of_alpha_strings_is_medium(self):
        pw = list("abcdefgh")
        assert password_strength(pw) == "medium"
