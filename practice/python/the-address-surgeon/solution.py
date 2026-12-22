#def parse_address(address: str):
 # parts = address.split(",")
  
 # street = parts[0]. strip()
 # city = parts [1]. strip()
  
  #state_zip = parts[2].strip().split()
  #s#tate = state_zip[0]
  #zip_code = state_zip[1]
  
  #return {
    #  "street": street,
     # "city":  city, 
      #"state": state, 
     # "zip": zip_code, 
   #}
  
#result = parse_address("123 Main ST, Springfield, IL 62704")
#print(result)




#Q2

#def parse_address(address: str):
 # parts = address.split(",")
  
  #street = parts [0].strip()
  #city = parts [1].strip()
  
  #state_zip = parts [2].strip().split()
  #state = state_zip[0]
  #zip_code = state_zip[1]

  #return {
   # "street": street,
    #"city": city, 
    #"state": state,
    #"zip": zip_code, 
#}
#address = "456 Oak Avenue, Chicago, IL 60601"
#result = parse_address(address)
#print(result)






#Q3

def parse_address(address: str):
  parts = address.split(",")
  
  street = parts[0].strip()
  city = parts[1].strip()
  
  state_zip= parts[2].strip().split()
  state = state_zip[0]
  zip_code = state_zip[1]
  
  return{
    "street": street, 
    "city": city, 
    "state": state,
    "zip": zip_code,
    }
address = "10 Elm St, Boston, MA 02108"
result = parse_address(address)
print(result)
