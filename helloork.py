user_input='I love south indian movies'
result=" ".join(user_input.split()[::-1]).title()
print(result)

# output(Movies Indian South Love I)


user_input='laxman.kc123@gmail.com'
step1=user_input.split('@')[0]
step2=step1.replace('.','')
print(step2)
