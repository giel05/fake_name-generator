from faker import Faker


# fake = Faker()


# print(fake.name(), fake.job(), fake.date_of_birth(), fake.country())

fake = Faker()

fake_names = []

for i in range(10):
    fake_names.append(fake.name())


print(fake_names)





