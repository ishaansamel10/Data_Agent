import psycopg2

class DatabaseUtil:

    def __init__(self, db_config):
        self.db_config = db_config

        try:
            self.connection = psycopg2.connect(**db_config)
        
        except Exception as e:
            print(f"Error connecting to the database: {e}")
            self.connection = None



    def schema_details(self, schema_name):

        schema_info_context = ""

        connection=self.connection
        cursor=connection.cursor()

        schema_info_context=f"Database Schema: {schema_name}"

        cursor.execute("Select table_name from information_schema.tables where table_schema=%s;",(schema_name,))
        tables_list=cursor.fetchall()

        for table in tables_list:
            table_name=table[0]
            schema_info_context=f"{schema_info_context}\nTable: {table_name}"

            cursor.execute("select column_name, data_type from information_schema.columns where table_name=%s;",(table_name,))
            columns_list=cursor.fetchall()
            
            for column in columns_list:
                column_name=column[0]
                data_type=column[1]
                schema_info_context=f"{schema_info_context} Column: {column_name}, Data Tpe: {data_type}\n"

            cursor.execute{f"Select * from {schema_name}.{table_name} Limit 5;"}



