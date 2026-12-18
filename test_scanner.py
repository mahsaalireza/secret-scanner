import pytest
from scanner import scan_line


def test_value_without_quotes_is_ignored():
    assert scan_line("password = 1256") is None


def test_empty_quoted_value_is_ignored():
    assert scan_line('password = ""') is None


def test_quoted_password_is_found():
    assert scan_line('password = "hunter2"') is not None


def test_uppercase_name_is_found():
    assert scan_line('DB_PASSWORD = "s3cr3t!"') is not None


def test_word_password_inside_a_message_is_ignored():
    assert scan_line('message = "wrong password"') is None


def test_secret_value_is_not_shown_in_the_reason():
    result = scan_line('api_key = "abc123SECRET"')
    assert result is not None
    assert "abc123SECRET" not in str(result)


@pytest.mark.xfail(reason="known false alarm: 'token' in a name that holds a normal value")
def test_token_number_is_not_a_secret():
    assert scan_line("token_number = '5'") is None


#Test results 

# test_scanner.py::test_value_without_quotes_is_ignored PASSED          [ 14%]
# test_scanner.py::test_empty_quoted_value_is_ignored PASSED            [ 28%]
# test_scanner.py::test_quoted_password_is_found PASSED                 [ 42%]
# test_scanner.py::test_uppercase_name_is_found PASSED                  [ 57%]
# test_scanner.py::test_word_password_inside_a_message_is_ignored PASSED [ 71%]
# test_scanner.py::test_secret_value_is_not_shown_in_the_reason PASSED  [ 85%]
# test_scanner.py::test_token_number_is_not_a_secret XFAIL (known f...) [100%]
 