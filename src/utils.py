import subprocess

def is_tor_enabled():
  output = subprocess.run(
    ["systemctl", "is-active", "tor"],
    capture_output=True,
    text=True
  )

  result = output.stdout.strip()

  is_enabled = True if result == "active" else False
  
  return is_enabled