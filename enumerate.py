import hid

for d in hid.enumerate():
    print(
        f"VID: {d['vendor_id']:04X} | "
        f"PID: {d['product_id']:04X} | "
        f"Interface: {d['interface_number']} | "
        f"Manufacturer: {d['manufacturer_string']} | "
        f"Product: {d['product_string']}"
    )
