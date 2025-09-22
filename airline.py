import pandas as pd
import re
from io import StringIO

data = 'Airline Code;DelayTimes;FlightCodes;To_From\nAir Canada (!);[21, 40];20015.0;WAterLoo_NEWYork\n<Air France> (12);[];;Montreal_TORONTO\n(Porter Airways. );[60, 22, 87];20035.0;CALgary_Ottawa\n12. Air France;[78, 66];;Ottawa_VANcouvER\n""".\\.Lufthansa.\\.""";[12, 33];20055.0;london_MONTreal\n'

def transform_data(data_string):
    # Read the data into a DataFrame
    df = pd.read_csv(StringIO(data_string), sep=';')

    # print("Original DataFrame:")
    # print(df)
    # print("\n" + "="*50 + "\n")

    flight_codes = df['FlightCodes'].copy()

    valid_codes=[]
    for i, code in enumerate(flight_codes):
        if pd.notna(code) and str(code).replace('.','').isdigit():
            valid_codes.append((i,float(code)))
    
    if valid_codes:
        base_code=int(valid_codes[0][1])
        for i in range(len(flight_codes)):
            if pd.isna(flight_codes.iloc[i]) or flight_codes.iloc[i]==':':
                expected_code = base_code + (i*10)
                flight_codes.iloc[i] = expected_code
            else:
                flight_codes.iloc[i]=int(float(flight_codes.iloc[i]))
    df['FlightCodes']=flight_codes.astype(int)

    to_from_split=df['To_From'].str.split('_',expand=True)
    df['To']=to_from_split[0].str.upper()
    df['From']=to_from_split[1].str.upper() 
    
    df=df.drop('To_From',axis=1)    

    def clean_airline_code(code):
        if pd.isna(code):
            return code
        
        # Remove leading/trailing punctuation and quotes
        # Keep only letters, numbers, and spaces
        cleaned = re.sub(r'^[^\w\s]+|[^\w\s]+$', '', str(code))
        # Remove extra punctuation but keep spaces between words
        cleaned = re.sub(r'[^\sa-zA-Z]', '', cleaned)
        # Clean up multiple spaces
        cleaned = re.sub(r'\s+', ' ', cleaned).strip()
        
        return cleaned
        
    df['Airline Code'] = df['Airline Code'].apply(clean_airline_code)
        
    return df

# Transform the data
transformed_df = transform_data(data)

print("Transformed DataFrame:")
print(transformed_df)                          
