print("🔍 WEBSITE URL CHECKER 🔍")
url = input("🌐 Enter a website URL: ").strip()

if url.lower().startswith("https://"):
    print("🔐 This website uses HTTP (secure)")
elif url.lower().startswith("http://"):
    print("👀 This website uses HTTP (not secure)")
else:
    print("❌ This doesn't look like a complete URL")