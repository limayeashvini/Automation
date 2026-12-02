#5. Count log levels and print the errors

logs = [
"2026-11-30 10:01:02 INFO Login page opened",
"2026-11-30 10:01:05 ERROR Element not found: #login-btn",
"2026-11-30 10:01:07 WARN Retrying click",
"2026-11-30 10:01:09 INFO Login successful",
"2026-11-30 10:01:15 ERROR Timeout waiting for dashboard",
]

n_info=[]
n_worn=[]
n_error=[]

for n in logs:
    if "info" in n.lower():
        n_info.append(n)
    elif "warn" in n.lower():
        n_worn.append(n)
    elif "error" in n.lower():
        n_error.append(n)

print(f"Logins contain\n {len(n_info)} info logs\n{len(n_worn)} worning logs\n{len(n_error)} error logs")