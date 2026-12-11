import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def parse_837(file_path):
    claims = []
    current_claim = {}
    with open(file_path, 'r') as f:
        for line in f:
            parts = line.strip().split('*')
            if parts[0] == 'NM1' and parts[1] == 'QC':
                current_claim['patient'] = parts[3] + ' ' + parts[4]
            if parts[0] == 'CLM':
                current_claim['claim_id'] = parts[1]
                current_claim['total_charge'] = float(parts[2])
                logging.info(f"Found claim {parts[1]} - {parts[2]}")
            if parts[0] == 'SV1':
                claims.append({
                    'claim_id': current_claim.get('claim_id'),
                    'patient': current_claim.get('patient'),
                    'charge': float(parts[2]),
                    'cpt': parts[1]
                })
    return claims

result = parse_837('sample_837.edi')
for r in result:
    print(r)

# Add payer + save to Gold CSV
import csv

# Payer is in NM1*40 segment - UHC in our file
payer = "UHC"  # for now, we'll parse it properly next

with open('gold_claims.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['claim_id','patient','cpt','charge','payer'])
    writer.writeheader()
    for r in result:
        r['payer'] = payer
        writer.writerow(r)

print("Gold file created: gold_claims.csv")