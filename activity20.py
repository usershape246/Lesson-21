#Activity 1:
d1 = { "ID1" :
      {"Name": ["Grayson"],
       "Class": [103],
       "Subject_Integration": ["Science, Arts, Math"]
       },
       "ID2" :
       {"Name": ["Ayaan"],
        "Class": [105],
        "Subject_Integration": ["English, Music, Math"],
        },
        "ID3" :
       {"Name": ["Bear"],
        "Class": [104],
        "Subject_Integration": ["Gym, Practical Arts, Music"],
        },
        "ID4" :
       {"Name": ["Bear"],
        "Class": [104],
        "Subject_Integration": ["Gym, Practical Arts, Music"],
        },
}

result = {}

for key,value in d1.items():
    if value not in result.values():
        result[key] = value

print(result)

#Activity 2:
test_dict = {
    "s":67,
    "b":67,
    "r":67,
    "f":41,
    "s":67
}
print("The original dictionary is :",test_dict)
K = 67
res = 0
for key in test_dict:
    if test_dict[key] == K:
        res = res + 1
print("Frequency of K is :", str(res))

#Activity 3:
country_code = {
    "India" : "0091",
    "Australia" : "0025",
    "United Arab Emirates" : "00977"
    }

print("Country code of India -")
print(country_code.get("India", "Not Found"))

print("Country code of Japan -")
print(country_code.get("Japan", "Not Found"))