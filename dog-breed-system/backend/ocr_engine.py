import easyocr
import re

reader = easyocr.Reader(['en'], gpu=False)

def extract_owner_details(image_path):
    """
    Extracts Owner Name, Address, and Gender from Aadhaar Card image
    Extremely robust against noisy instruction paragraphs, empowered by highly accurate EasyOCR.
    """
    result = reader.readtext(image_path, detail=0)
    
    # NEW SEMANTIC SEPARATION LAYER: 
    # Aggressively discard lines packed with instruction-style noise buzzwords
    noise_keywords = [
        'should', 'updated', 'enrollment', 'helps', 'avail', 'various', 'government',
        'benefit', 'keep', 'mobile', 'feature', 'lock', 'unlock', 'biometric',
        'security', 'using', 'entities', 'consent', 'authority', 'download', '1947', 'uidai',
        'enrolmeni', 'govemment', 'beneliis', 'doxnload', 'blometncs', 'secunty', 'identification'
    ]
    
    clean_lines = []
    for line in result:
        words = line.lower().split()
        match_count = sum(1 for w in words if any(noise in w for noise in noise_keywords))
        
        # Discard line if it contains heavily instructional rhetoric
        if match_count >= 1 and len(words) > 5:
            continue
        elif match_count >= 2:
            continue
            
        clean_lines.append(line)
        
    raw_text = " ".join(clean_lines)
    
    name = "Not Found"
    gender = "Not Found"
    address = ""
    
    # 1. Gender Extraction
    if re.search(r'\b(FEMALE|Female|female)\b', raw_text):
        gender = "Female"
    elif re.search(r'\b(MALE|Male|male)\b', raw_text):
        gender = "Male"
        
    # 2. Address Extraction: Slice off the massive instruction blocks
    address_chunk = raw_text
    
    split_keywords = ['Authority of India', 'GOVERNMENT OF INDIA', 'help@uidai', 'enrollment', '1947', 'Unique Identification']
    
    for kw in split_keywords:
        if re.search(kw, address_chunk, re.IGNORECASE):
            address_chunk = re.split(kw, address_chunk, flags=re.IGNORECASE)[-1]
            
    # Check if there's an explicit "Address:" label in the chunk
    address_match = re.search(r'(Address|ADD|S/O|D/O|W/O|C/O)[\s:]*(.*?\d{6})', address_chunk, re.IGNORECASE)
    if address_match:
        address = address_match.group(2).strip()
    else:
        # Fallback: Just take all text up to the PIN code in our highly filtered chunk
        pin_match = re.search(r'(.*?)(\d{6})', address_chunk)
        if pin_match:
            address = pin_match.group(1).strip() + " " + pin_match.group(2)
        else:
            address = address_chunk

    # Remove noise artifacts from the extracted Address
    if address:
        address = re.sub(r'\b(DOB|Year of Birth|YOB|MALE|FEMALE|Male|Female|\d{2}/\d{2}/\d{4})\b', '', address, flags=re.IGNORECASE)
        address = re.sub(r'[^A-Za-z0-9\s,\.\-/#]', '', address)
        address = re.sub(r'\s+', ' ', address).strip()
        
    # 3. Name Extraction
    name_match = re.search(r'([A-Z][a-zA-Z\s]+?)\s+(?:DOB|Year of Birth|YOB|Male|Female)', raw_text, re.IGNORECASE)
    if name_match:
        possible_name = name_match.group(1).strip()
        possible_name = re.sub(r'\d+', '', possible_name).strip()
        if len(possible_name) > 3 and not re.search(r'(GOV|INDIA|GOVERMENT|GOVERNMENT)', possible_name, re.IGNORECASE):
            name = possible_name
            
    if name == "Not Found" and len(result) > 1:
        for line in result:
            upper_line = line.upper()
            if 'GOV' not in upper_line and 'INDIA' not in upper_line and len(line) > 3:
                if re.match(r'^[A-Za-z\s\.]+$', line):
                    name = line
                    break

    return {
        "name": name,
        "gender": gender,
        "address": address
    }

