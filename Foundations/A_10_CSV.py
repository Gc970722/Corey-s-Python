import csv

# with open ('dummy_user_records.csv','r') as csv_file:
#     csv_reader = csv.reader(csv_file);

#     with open ('A_10_new_names.csv', 'w') as new_file:
#         csv_writer = csv.writer(new_file, delimiter = '\t')
    
#         for line in csv_reader:
#             csv_writer.writerow(line);


with open ('dummy_user_records.csv','r') as csv_file:
    csv_reader1 = csv.DictReader(csv_file);

    # for line in csv_reader:
    #     print(line)

    with open ('A_10_new_names.csv', 'w') as new_file:
        fieldNames = ['f_name', 'l_name', 'e_mail']
        # csv_writer = csv.DictWriter(new_file, fieldnames=fieldNames, delimiter = '\t')
        csv_writer = csv.DictWriter(new_file, fieldnames=fieldNames, delimiter='\t')

        csv_writer.writeheader();

        for line in csv_reader1:
            csv_writer.writerow(line);