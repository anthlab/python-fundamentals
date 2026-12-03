"""Examples of basic Python syntax."""

username = "analyst"
failed_logins = 12
total_attempts = 80
is_blocked = False

failure_rate = failed_logins / total_attempts * 100

print(f"User: {username}")
print(f"Failed login rate: {failure_rate:.2f}%")
print(f"Blocked: {is_blocked}")
print(type(failed_logins))

# input() returns text, even when the user types digits.
port_text = "22"
port = int(port_text)
print(f"SSH port: {port}")
print(f"Port is 22: {port == 22}")
