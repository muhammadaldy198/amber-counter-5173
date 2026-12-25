import os

TEXT = """Twenty Receipts Typed. Sold to: Market stallholders whose receipts live in a shoebox. Price: $6 for every 20 receipts; no subscription.
The page: Twenty Receipts Typed / For market stallholders whose receipts live in a shoebox. / $6 for every 20 receipts. No subscription. / Example rows, invented to show the…
The Visitor, 74 out of 100: Good rows, and the example says it is one. Where is the part that tells me what a blank looks like in the sheet?
The page now: Twenty Receipts Typed / For market stallholders whose receipts live in a shoebox. / $6 for every 20 receipts. No subscription. / Example rows, invented to show the work: / 3 May | Bakery stall | 40 rolls | 18.00 / 3 May | Fuel | Van, half tank | 25.50 / 4 May | Market office | Pitch fee, Saturday | 30.00 / No customer is quoted here. That is the shape of your spreadsheet. /…
The Visitor, 88 out of 100, it stays: Blank row shown, and I see what I send and what comes back. Stallholder shoebox, sorted. I would keep this one."""

assert 1 <= len(TEXT) <= 1000
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
