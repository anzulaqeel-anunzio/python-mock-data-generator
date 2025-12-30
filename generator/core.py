# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

from faker import Faker

fake = Faker()

def generate_insert_statements(config):
    table = config.get("table_name", "data")
    count = config.get("row_count", 10)
    cols = config.get("columns", [])
    
    statements = []
    
    col_names = ", ".join([c["name"] for c in cols])
    
    for _ in range(count):
        values = []
        for col in cols:
            faker_type = col.get("type", "text")
            
            # Map simple types to Faker methods
            if hasattr(fake, faker_type):
                val = getattr(fake, faker_type)()
            else:
                val = fake.text()
            
            # Sanitization for SQL
            val_str = str(val).replace("'", "''")
            values.append(f"'{val_str}'")
            
        val_str = ", ".join(values)
        statements.append(f"INSERT INTO {table} ({col_names}) VALUES ({val_str});")
        
    return statements

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
