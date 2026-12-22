#def compare_tags(tags_a, tags_b):
  
  #set_a = set(tags_a)
  #set_b = set(tags_b)
    # Convert lists to sets to remove duplicates
    
      # Find tags that exist in both lists
  #both = sorted (set_a & set_b)
      
        # Find tags that exist only in tags_a
        
  #only_a = sorted (set_a - set_b)
        
          # Find tags that exist only in tags_b
          
  #only_b = sorted (set_b - set_a)
          
  #return {
   #"both" : both, 
  # "only_a" : only_a, 
 #  "only_b" : only_b
#}

#tags_a = ["python", "sql", "spark"]
#tags_b = ["sql", "spark", "airflow"]
# Test the function
#print(compare_tags(tags_a, tags_b))


######


def compare_tags(tags_a, tags_b):
    set_a = set(tags_a)
    set_b = set(tags_b)
        # Convert lists to sets to remove duplicates


    both = sorted(set_a & set_b)

            # Find tags that exist in both lists
    only_a = sorted (set_a - set_b)
            # Find tags that exist only in tags_a

            # Find tags that exist only in tags_b
    only_b = sorted(set_b - set_a)

    return {
      "both": both,
        "only_a": only_a, 
        "only_b": only_b, 
 }

tags_a = ["redis","kafka","nginx","redis","docker"]
tags_b = ["docker","kafka","grafana","prometheus","grafana"]


print(compare_tags(tags_a, tags_b))
