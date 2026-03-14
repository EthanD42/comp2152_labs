# Lab 10 - Create functions to automate our query execution and fetching


# Prepare and execute the query
def query_executor(cursor, query_name):
    print("---")
    print("Query: " + str(query_name))
    cursor.execute(query_name)
    return cursor


def query_responder(cursor, fetch_type, fetch_amount=3):
    if fetch_type == "fetchall":
        all_rows = cursor.fetchall()
        for row in all_rows:
            print(row)

    elif fetch_type == "fetchmany":
        all_rows = cursor.fetchmany(fetch_amount)

        for row in all_rows:
            print(row)

    elif fetch_type == "fetchone":
        all_rows = cursor.fetchone()
        print(all_rows)

    else:
        print("The fetch type must be valid")

    return all_rows

