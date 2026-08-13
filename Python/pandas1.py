import pandas as pd
df = pd.read_csv('C:/Users/KC/Downloads/New Text Document.csv')
print(df) #only returns first 5 and last 5 rows
print('TCS Employee List:',df.to_string())
dataset = {
    'Cars' : ['Suzuki','Volvo','Ford','Honda'],
    'passings' : [3,7,2,9]
}
myvar = pd.DataFrame(dataset)
print (myvar)
print(pd.__version__)
a = ['Apple','Banana','Cherry']
var = pd.Series(a,index = [1,2,3])
print(var[1])
print(var)
calories = {"day1": 420, "day2": 380, "day3": 390}
myvar = pd.Series(calories)
print(myvar)
print(var.loc[[1,2]]) # refering data of 1st row,2nd row
data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}
df = pd.DataFrame(data, index = ["day1", "day2", "day3"])
print(df) 
print(df.loc["day1"])
# No of rows displayed
print(pd.options.display.max_rows)
# If the no. of rows are more than this number,only first 5 and last 5 displayed
pd.options.display.max_rows = 10000

#json files,syntax same as python dictionary
df = pd.read_json('C:/Users/KC/Downloads/json1.json')
print(df.to_string())
data = {
  "Duration":{
    "0":60,
    "1":60,
    "2":60,
    "3":45,
    "4":45,
    "5":60
  },
  "Pulse":{
    "0":110,
    "1":117,
    "2":103,
    "3":109,
    "4":117,
    "5":102
  },
  "Maxpulse":{
    "0":130,
    "1":145,
    "2":135,
    "3":175,
    "4":148,
    "5":127
  },
  "Calories":{
    "0":409,
    "1":479,
    "2":340,
    "3":282,
    "4":406,
    "5":300
  }
}
df = pd.DataFrame(data)
print (df)

#Analysing Data
df = pd.read_csv('C:/Users/KC/Downloads/data.csv')
print(df.head(10)) #Print first 10 lines of Dataframe ,.head() returns 5 lines , .tail works similarly
print(df.info())

