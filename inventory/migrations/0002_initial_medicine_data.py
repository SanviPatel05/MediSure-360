from django.db import migrations

def populate_initial_medicines(apps, schema_editor):
    """
    Populates the database with an initial set of 20 medicines.
    """
    # We get the model from the versioned app registry to handle historical models
    Medicine = apps.get_model('inventory', 'Medicine')

    initial_medicines = [
        # --- List of 20 Sample Medicines ---
        {
            "name": "Paracetamol 500mg", "manufacturer": "Apex Pharma", "batch_number": "APX1001",
            "location": "A1", "purchase_price": 0.50, "selling_price": 1.00,
            "expiry_date": "2026-12-31", "quantity_in_stock": 500
        },
        {
            "name": "Amoxicillin 250mg", "manufacturer": "Global Health", "batch_number": "GHL2502",
            "location": "B2", "purchase_price": 2.20, "selling_price": 4.50,
            "expiry_date": "2026-10-20", "quantity_in_stock": 250
        },
        {
            "name": "Ibuprofen 200mg", "manufacturer": "PainFree Inc.", "batch_number": "PFI3003",
            "location": "A2", "purchase_price": 1.10, "selling_price": 2.25,
            "expiry_date": "2027-01-15", "quantity_in_stock": 1000
        },
        {
            "name": "Loratadine 10mg", "manufacturer": "AllergyCure", "batch_number": "ALC4004",
            "location": "C1", "purchase_price": 3.00, "selling_price": 5.50,
            "expiry_date": "2026-08-01", "quantity_in_stock": 150
        },
        {
            "name": "Metformin 500mg", "manufacturer": "WellLife", "batch_number": "WLF5005",
            "location": "D3", "purchase_price": 4.50, "selling_price": 8.00,
            "expiry_date": "2026-11-30", "quantity_in_stock": 300
        },
        {
            "name": "Atorvastatin 20mg", "manufacturer": "Global Health", "batch_number": "GHL6006",
            "location": "B1", "purchase_price": 10.00, "selling_price": 18.50,
            "expiry_date": "2027-05-10", "quantity_in_stock": 450
        },
        {
            "name": "Omeprazole 20mg", "manufacturer": "Apex Pharma", "batch_number": "APX7007",
            "location": "A3", "purchase_price": 3.20, "selling_price": 6.00,
            "expiry_date": "2026-09-22", "quantity_in_stock": 220
        },
        {
            "name": "Amlodipine 5mg", "manufacturer": "WellLife", "batch_number": "WLF8008",
            "location": "D1", "purchase_price": 2.80, "selling_price": 5.25,
            "expiry_date": "2027-02-28", "quantity_in_stock": 600
        },
        {
            "name": "Cetirizine 10mg", "manufacturer": "AllergyCure", "batch_number": "ALC9009",
            "location": "C2", "purchase_price": 1.50, "selling_price": 3.00,
            "expiry_date": "2027-07-14", "quantity_in_stock": 800
        },
        {
            "name": "Ventolin Inhaler", "manufacturer": "Respira Co.", "batch_number": "RSC1010",
            "location": "E1", "purchase_price": 15.00, "selling_price": 25.00,
            "expiry_date": "2026-12-01", "quantity_in_stock": 80
        },
        {
            "name": "Ciprofloxacin 500mg", "manufacturer": "Global Health", "batch_number": "GHL1111",
            "location": "B3", "purchase_price": 8.00, "selling_price": 15.00,
            "expiry_date": "2026-06-18", "quantity_in_stock": 120
        },
        {
            "name": "Diclofenac Gel", "manufacturer": "PainFree Inc.", "batch_number": "PFI1212",
            "location": "A4", "purchase_price": 5.50, "selling_price": 9.75,
            "expiry_date": "2027-08-30", "quantity_in_stock": 250
        },
        {
            "name": "Warfarin 5mg", "manufacturer": "WellLife", "batch_number": "WLF1313",
            "location": "D2", "purchase_price": 6.00, "selling_price": 11.50,
            "expiry_date": "2026-10-10", "quantity_in_stock": 95
        },
        {
            "name": "Folic Acid 5mg", "manufacturer": "Apex Pharma", "batch_number": "APX1414",
            "location": "A1", "purchase_price": 0.80, "selling_price": 1.50,
            "expiry_date": "2027-11-05", "quantity_in_stock": 1500
        },
        {
            "name": "Sertraline 50mg", "manufacturer": "MindWell", "batch_number": "MWL1515",
            "location": "F1", "purchase_price": 12.50, "selling_price": 22.00,
            "expiry_date": "2027-04-12", "quantity_in_stock": 180
        },
        {
            "name": "Glucosamine Sulphate", "manufacturer": "JointCare", "batch_number": "JTC1616",
            "location": "G2", "purchase_price": 20.00, "selling_price": 35.00,
            "expiry_date": "2026-09-01", "quantity_in_stock": 70
        },
        {
            "name": "Vitamin D3 1000IU", "manufacturer": "Apex Pharma", "batch_number": "APX1717",
            "location": "A2", "purchase_price": 4.00, "selling_price": 7.50,
            "expiry_date": "2027-12-31", "quantity_in_stock": 900
        },
        {
            "name": "Ranitidine 150mg", "manufacturer": "Global Health", "batch_number": "GHL1818",
            "location": "B1", "purchase_price": 3.50, "selling_price": 6.50,
            "expiry_date": "2026-05-25", "quantity_in_stock": 8
        },
        {
            "name": "Levothyroxine 50mcg", "manufacturer": "WellLife", "batch_number": "WLF1919",
            "location": "D4", "purchase_price": 2.10, "selling_price": 4.00,
            "expiry_date": "2027-03-19", "quantity_in_stock": 400
        },
        {
            "name": "Ondansetron 4mg", "manufacturer": "Apex Pharma", "batch_number": "APX2020",
            "location": "A3", "purchase_price": 1.80, "selling_price": 3.50,
            "expiry_date": "2026-02-15", "quantity_in_stock": 210
        },
    ]

    # Create Medicine objects from the list for efficiency
    medicines_to_create = [Medicine(**data) for data in initial_medicines]
    Medicine.objects.bulk_create(medicines_to_create)


class Migration(migrations.Migration):

    dependencies = [
        ('inventory', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(populate_initial_medicines),
    ]