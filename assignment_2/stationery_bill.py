
# 1. <p>Create 'stationery_bill.py' for a fictional stationery shop whose name you invent. Start with a multiline comment holding your name and today's date, then define snake_case variables notebook_qty = 5, notebook_rate = 62, pen_box_qty = 2, pen_box_rate = 148, file_qty = 1 and file_rate = 165. Print each item's amount with a one-line comment above each print. Run it from the terminal; the amounts must be 310, 296 and 165.</p>

# Shop name
shop_name = "Smart Stationery Shop"

# Notebook details
notebook_qty = 5
notebook_rate = 62

# Pen box details
pen_box_qty = 2
pen_box_rate = 148

# File details
file_qty = 1
file_rate = 165

# Print notebook amount
print("Notebook Amount:", notebook_qty * notebook_rate)

# Print pen box amount
print("Pen Box Amount:", pen_box_qty * pen_box_rate)

# Print file amount
print("File Amount:", file_qty * file_rate)


print("-------------------------------------------------------------")

# 2.<p>Extend 'stationery_bill.py' with variables subtotal, discount_rate = 0.05, discount_amount, gst_rate = 0.05 (charged on the discounted amount) and final_bill, and print each. Then re-assign notebook_rate to 64 and print final_bill again (about 769.07 before, about 779.05 after). Re-assign bill_status from 0 to 'PAID' to see dynamic typing. Constraint: Do not use type(), casting or f-strings yet.</p>

# Calculate subtotal
subtotal = (notebook_qty * notebook_rate) + (pen_box_qty * pen_box_rate) + (file_qty * file_rate)
print("Subtotal:", subtotal)

# Calculate discount
discount_rate = 0.05
discount_amount = subtotal * discount_rate
print("Discount Amount:", discount_amount)

# Calculate GST on discounted amount
gst_rate = 0.05
gst_amount = (subtotal - discount_amount) * gst_rate
print("GST Amount:", gst_amount)

# Calculate final bill
final_bill = (subtotal - discount_amount) + gst_amount
print("Final Bill:", final_bill)

# Update notebook rate
notebook_rate = 64

# Recalculate subtotal
subtotal = (notebook_qty * notebook_rate) + (pen_box_qty * pen_box_rate) + (file_qty * file_rate)

# Recalculate discount
discount_amount = subtotal * discount_rate

# Recalculate GST
gst_amount = (subtotal - discount_amount) * gst_rate

# Recalculate final bill
final_bill = (subtotal - discount_amount) + gst_amount
print("Updated Final Bill:", final_bill)

# Demonstrate dynamic typing
bill_status = 0
print("Bill Status:", bill_status)

bill_status = "PAID"
print("Updated Bill Status:", bill_status)
