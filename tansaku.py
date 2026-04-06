import subprocess
import sys
import os

def run_command(cmd):
    print(f"\n[+] Running: {cmd}")
    result = subprocess.run(cmd, shell=True)

    if result.returncode != 0:
        print(f"[!] Failed: {cmd}")
        return False

    print(f"[✓] Success")
    return True


def file_not_empty(path):
    return os.path.exists(path) and os.path.getsize(path) > 0


def main():
    # گرفتن input file
    domain_file = input("Enter domain file (default: domains.txt): ").strip()
    if not domain_file:
        domain_file = "domains.txt"

    if not os.path.exists(domain_file):
        print("[X] Domain file not found!")
        sys.exit(1)

    # Extract first domain for crt.sh (simple approach)
    with open(domain_file) as f:
        first_domain = f.readline().strip()

    commands = [
        f"subfinder -dL {domain_file} -all -recursive -o subdomains.txt",

        f"curl -s https://crt.sh/?q={first_domain}&output=json | jq -r '.[].name_value' | grep -Po '(\\w+\\.\\w+\\w+)$' | anew subdomains.txt",

        "httpx -l subdomains.txt -ports 443,80,8080,8000,8888 -threads 200 -o subdomains_alive.txt",

        "gau < subdomains_alive.txt > params.txt",

        "uro params.txt -o filterparam.txt",

        "grep '.js$' filterparam.txt > jsfiles.txt",

        "uro jsfiles.txt | anew jsfiles.txt",

        "while read url; do python3 /home/z403/scripts/SecretFinder/SecretFinder.py -i $url -o cli >> secret.txt; done < jsfiles.txt"
    ]

    # Execution logic
    for i, cmd in enumerate(commands):
        success = run_command(cmd)

        if not success:
            print(f"[X] Stopping at step {i+1}")
            sys.exit(1)

        # Optional validation checks
        if i == 0 and not file_not_empty("subdomains.txt"):
            print("[X] subdomains.txt is empty. Stopping.")
            sys.exit(1)

        if i == 2 and not file_not_empty("subdomains_alive.txt"):
            print("[X] No alive subdomains found. Stopping.")
            sys.exit(1)

    print("\n🎯 Recon pipeline completed successfully!")


if __name__ == "__main__":
    main()
