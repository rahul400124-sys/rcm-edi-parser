import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def parse_835(file_path):
    result = {}
    with open(file_path, 'r') as f:
        for line in f:
            # Text to Columns in Python - split by '*'
            parts = line.strip().split('*')

            # CLP = Claim Payment
            # CLP*CLAIM001*1*32000*27000*5000
            # parts: 0=CLP, 1=ClaimID, 3=Billed, 4=Paid, 5=PatientResp
            if parts[0] == 'CLP':
                result['claim_id'] = parts[1]
                result['billed'] = float(parts[3])
                result['paid'] = float(parts[4])
                result['patient_resp'] = float(parts[5])
                logging.info(f"Found payment for {parts[1]}")

            # CAS = Adjustment / Denial Reason
            # CAS*CO*45*5000
            # parts: 0=CAS, 1=Group, 2=Reason Code, 3=Amount
            if parts[0] == 'CAS':
                result['adjust_group'] = parts[1]
                result['reason_code'] = parts[2]
                result['adjust_amount'] = float(parts[3])

    # Collection Rate = Paid / Billed
    if result.get('billed'):
        result['collection_rate'] = result['paid'] / result['billed']
    
    return result

data = parse_835('sample_835.edi')
print(data)
print(f"Collection Rate: {data['collection_rate']*100:.1f}%")
