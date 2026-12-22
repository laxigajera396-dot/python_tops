
"""
Name: Laxi Gajera
Date: 22-12-2026
"""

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
