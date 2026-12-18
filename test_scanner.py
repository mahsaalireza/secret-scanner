from scanner import scan_line
import pytest

def test_reports_password():
    assert scan_line("password = 1256") == "value assigned to password"



def test_reports_empty():
    assert scan_line(" '") is None


def test_reports_comment_statement_none():
    assert scan_line("password = password needs to be assigned") is None

@pytest.mark.xfail(reason="token_number is not a secret: known false alarm")
def test_reports_token_number_None():
    assert scan_line("token_number ='5'") is None


if __name__ == "__main__":
    test_reports_empty()
    test_reports_comment_statement_none()
    test_reports_token_number_None()
    test_reports_password()