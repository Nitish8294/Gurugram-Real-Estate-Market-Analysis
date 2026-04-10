import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv('data of gurugram real estate.csv') 
# print(df.head())
# print(df.columns.tolist())
# print(df.info())

# Data cleaning
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
# print(df.columns.tolist())
df = df.drop_duplicates()  # Remove duplicate rows
df.dropna(inplace=True)  # Remove rows with missing values



# Numeric Columns Cleaning
df['price']=df["price"].astype(str).str.replace(",","").astype(float)
df['area']=df["area"]=df["area"].astype(str).str.replace(",","").astype(int)
df['rate_per_sqft'] = df['rate_per_sqft'].astype(str).str.replace(",","").astype(float)
# print(df['rate_per_sqft'])


# Categarical Column Cleaning
df['status'] = df['status'].str.strip().str.lower()
df['rera_approval']=df['rera_approval'].str.strip().str.lower().replace({'approved by rera': True, 'not appproved by rera': False})

df['flat_type'] = df['flat_type'].str.strip().str.lower()
df=df.drop_duplicates()
print(df)
print(df.info())
# print(df['rera_approval'])




# Which is the costlieast flat in the dataset ?
costliest_flat = df.loc[df['price'].idxmax()]
print(costliest_flat)
"""
price                                1226300000.0
status                              ready to move
area                                        16500
rate_per_sqft                             74323.0
property_type    6 BHK Apartment in DLF Camellias
locality                                Sector 42
builder_name                    Provident Capital
rera_approval                not approved by rera
bhk_count                                       6
society                             DLF Camellias
company_name                                  DLF
flat_type                               apartment
Name: 2839, dtype: object
"""
print(f"The costliest flat is a {costliest_flat['flat_type']} located in {costliest_flat['locality']} with a price of {costliest_flat['price']/10000000}.  in croce")



#  Question 2: Which localty has the highest average price ?
avg_price_by_locality = df.groupby('locality')['price'].mean().sort_values(ascending=False)
highest_avg_price_locality = avg_price_by_locality.idxmax()
print(f"The locality with the highest average price is {highest_avg_price_locality} with an average price of and{avg_price_by_locality[highest_avg_price_locality]/10000000} crores.")
"""
The locality with the highest average price is Baliawas with an average price of 58.333333333333336 crores.
"""

# Question 3: Which  locality has the highest rate per  square foot ?
avg_rate_per_sqft_by_locality = df.groupby('locality')['rate_per_sqft'].mean().sort_values(ascending=False)
highest_rate_per_sqft_locality = avg_rate_per_sqft_by_locality.idxmax()
print(f"The locality with the highest average rate per square foot is {highest_rate_per_sqft_locality} with an average rate of {avg_rate_per_sqft_by_locality[highest_rate_per_sqft_locality]} per square foot.")

# The locality with the highest average rate per square foot is Sector 42 with an average rate of 55989.083333333336 per square foot.


# Question 4: Do Ready to move  properties cost  more than under construction properties  ?
avg_price_by_status = df.groupby('status')['price'].mean().sort_values(ascending=False)
print(avg_price_by_status)
ready_to_move_avg_price = avg_price_by_status.get('ready to move', 0)
under_construction_avg_price = avg_price_by_status.get('under construction', 0)
print(f"Average price of ready to move properties: {ready_to_move_avg_price/10000000} crores")
print(f"Average price of under construction properties: {under_construction_avg_price/10000000} crores")
if ready_to_move_avg_price > under_construction_avg_price:
    print("Ready to move properties cost more than under construction properties.")
else:
    print("Under construction properties cost more than ready to move properties.")


"""
status
resale                4.935384e+07
ready to move         4.152138e+07
under construction    3.957946e+07
new                   2.426667e+07
Name: price, dtype: float64
Average price of ready to move properties: 4.152138182283012 crores
Average price of under construction properties: 3.9579456443347887 crores
Ready to move properties cost more than under construction properties.

"""

# Question 5: Do Rera-approved properties command a price  premium ?
avg_price_by_rera_approval = df.groupby('rera_approval')['price'].mean().sort_values(ascending=False)
print(avg_price_by_rera_approval)
rera_approved_avg_price = avg_price_by_rera_approval.get(True, 0)
not_approved_avg_price = avg_price_by_rera_approval.get(False, 0)
print(f"Average price of Rera-approved properties: {rera_approved_avg_price/10000000} crores")
print(f"Average price of properties not approved by Rera: {not_approved_avg_price/10000000} crores")
if rera_approved_avg_price > not_approved_avg_price:
    print("Rera-approved properties command a price premium.")
else:
    print("Properties not approved by Rera command a price premium.")

"""

resale                4.935384e+07
ready to move         4.152138e+07
under construction    3.957946e+07
new                   2.426667e+07
Name: price, dtype: float64
Average price of ready to move properties: 4.152138182283012 crores
Average price of under construction properties: 3.9579456443347887 crores
Ready to move properties cost more than under construction properties.
rera_approval
not approved by rera    4.079015e+07
True                    3.860702e+07
Name: price, dtype: float64
Average price of Rera-approved properties: 3.8607015599192516 crores
Average price of properties not approved by Rera: 0.0 crores
Rera-approved properties command a price premium.

"""
# # Question 6 : How does area  impact  price ?
sns.scatterplot(x='area', y='price', data=df)
plt.title('Area vs Price')
plt.show()

"""
resale                4.935384e+07
ready to move         4.152138e+07
under construction    3.957946e+07
new                   2.426667e+07
Name: price, dtype: float64
Average price of ready to move properties: 4.152138182283012 crores
Average price of under construction properties: 3.9579456443347887 crores
Ready to move properties cost more than under construction properties.
rera_approval
not approved by rera    4.079015e+07
True                    3.860702e+07
Name: price, dtype: float64
Average price of Rera-approved properties: 3.8607015599192516 crores
Average price of properties not approved by Rera: 0.0 crores
Rera-approved properties command a price premium.
"""



# # Question 7: Which BHK configuration is most expensive ?
avg_price_by_bhk_count = df.groupby('bhk_count')['price'].mean().sort_values(ascending=False)
most_expensive_bhk_count = avg_price_by_bhk_count.idxmax()
print(f"The most expensive BHK configuration is {most_expensive_bhk_count} BHK with an average price of {avg_price_by_bhk_count[most_expensive_bhk_count]/10000000} crores.")


# # Question 8: Which properties type is the costlies ?
avg_price_by_flat_type = df.groupby('flat_type')['price'].mean().sort_values(ascending=False)
most_expensive_flat_type = avg_price_by_flat_type.idxmax()
print(f"The most expensive property type is {most_expensive_flat_type} with an average price of {avg_price_by_flat_type[most_expensive_flat_type]/10000000} crores.")

# # Question 9 :Do certain  builders price Higher ?
avg_price_by_builder = df.groupby('builder_name')['price'].mean().sort_values(ascending=False)
most_expensive_builder = avg_price_by_builder.idxmax()
print(f"The builder with the highest average price is {most_expensive_builder} with an average price of {avg_price_by_builder[most_expensive_builder]/10000000} crores.")

# # Question 10: Are largest homes more expensive  per sqft ?
sns.scatterplot(x='area', y='rate_per_sqft', data=df)
plt.title('Area vs Rate per Square Foot')
plt.show()

#
