import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def parse_835(file_path):
    result = {}
    seen_claims = set()

    with open(file_path) as f:
        lines = f.readlines()

        for line in lines:
            parts = line.strip().split('*')

            # Step 1: Only CLP lines, skip everything else
            if parts[0] != 'CLP':
                continue

            # DQ Check 1: Broken CLP line
            if len(parts) < 5:
                logging.warning("Skipping broken CLP line: {}".format(line.strip()))
                continue

            # DQ Check 3: Duplicate Claim
            if parts[1] in seen_claims:
                logging.warning("Duplicate Claim {} found, skipping".format(parts[1]))
                continue
            seen_claims.add(parts[1])

            # Get values
            result['claim_id'] = parts[1]
            result['billed'] = float(parts[3])
            result['paid'] = float(parts[4])
            result['patient_resp'] = float(parts[5]) if len(parts) > 5 else 0.0

            # DQ Check 2: Billed = 0
            if result['billed'] == 0:
                logging.error("Claim {} has Billed = 0, skipping".format(parts[1]))
                continue

            # DQ Check 2b: Paid > Billed - warn but don't skip
            if result['paid'] > result['billed']:
                logging.warning("Claim {} Paid {} > Billed {}, check!".format(parts[1], result['paid'], result['billed']))

            logging.info("Claim {} paid {}".format(parts[1], parts[4]))

    # Collection Rate
    if result.get('billed', 0) > 0:
        result['collection_rate'] = result['paid'] / result['billed']
    else:
        result['collection_rate'] = 0

    return result

if __name__ == "__main__":
    data = parse_835('sample_835.edi')
    print(data)
    print("Collection Rate: {:.1%}".format(data['collection_rate']))