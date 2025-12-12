my_set=(1.1.1.2.3.3.4.5.6.7.)
print(my_set)




my_set.add(8)
print(my_set)


friend_A={'muhtshin','mehrab','ben','suenga','rahi'}
friend_B={"ajuit","ben","tawfeed"}

#mutualfriends
mutual_friends=friend_A.intersection(friend_B)
print("Mutual friend:",mutual_friends)

#all friends:Union
all_friends=friend_A.union(friend_B)
print("All friends: ".all_friends)


#peoples in A's friend list but not in Bs list
#different
only_A=friend_A.difference(friend_B)
print('Only friends A:',only_A)


#suggested friends :symentric difference
#people who are friends ofAor B but not both

suggested=friend_A.symmetric_difference(friend_B)
print("suggested friends :",suggested)

important array 



import array as arr
array_num = arr.array("i",{1,3,5,3,7,9,3})
print("Original array:"+str(arry_num))
print("Number of occurences:"+str(array_num.count(3)))
array_num.revercse()
print(str(array_num))










