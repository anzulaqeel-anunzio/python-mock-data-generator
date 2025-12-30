# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import json
import os
from generator.core import generate_insert_statements

CONFIG_FILE = "config.json"
OUTPUT_FILE = "data.sql"

def main():
    print("Starting Mock Data Generator...")
    
    if not os.path.exists(CONFIG_FILE):
        print(f"Error: {CONFIG_FILE} not found.")
        return

    with open(CONFIG_FILE, "r") as f:
        config = json.load(f)

    statements = generate_insert_statements(config)
    
    with open(OUTPUT_FILE, "w", encoding='utf-8') as f:
        for stmt in statements:
            f.write(stmt + "\n")
            
    print(f"Generated {len(statements)} inserts in {OUTPUT_FILE}")

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
