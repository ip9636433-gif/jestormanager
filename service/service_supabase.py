from core.supabase_client import SupabaseClient

class ServicesDB:
    def __init__(self):
        self.supabase = SupabaseClient().get_client()
    
    # Obtener datos de una tabla
    def get_data(self, table: str = '', columns: str = '', tenant_id: str = ''):
        if not table or not columns:
            return {"error": "Table and columns parameters are required."}
        
        try:

            res = (
                self.supabase
                .table(table)
                .select(columns)
                .eq("company_id", tenant_id)
                .execute()
            )

            return res
        except Exception as e:
            print("\nError al obtener datos de la base de datos: ", str(e), "\n")
            return False
    
    # Buscar por ID
    def get_by_id(self, product_id=None, company_id=None, table=None, columns=None):
        if not table or not columns:
            return {"error": "Table and columns parameters are required."}
    
        try:

            res = (
                self.supabase
                .table(table)
                .select(columns)
                .eq("id", product_id)
                .eq("company_id", company_id)
                .execute()
            )
            return res
        except Exception as e:
            print("\nError al obtener datos de la base de datos: ", str(e), "\n")
            return "\nError al obtener datos de la base de datos: ", str(e), "\n"

    # Buscar por nombre
    def search_data(self, table=None, columns=None, column=None, value=None):
        if not table or not columns or not column or value is None:
            return {"error": "Missing parameters."}

        try:

            res = (
                self.supabase
                .table(table)
                .select(columns)
                .like(column, value)
                .execute()
            )


            return res.data

        except Exception as e:
            print({"error": str(e)})
            return False

    # Insertar una nueva entidad en supabase
    def insert_data(self, table=None, data=None):
        if not table or not data:
            return {"error": "Table and data parameters are required."}
        
        try:
            res = (
                self.supabase
                .table(table)
                .insert(data)
                .execute()
            )
            return {'response': 'Los datos se guartdaron en la base de datos'
            }
        except Exception as e:
            print("\nError al insertar datos en la base de datos: ", str(e), "\n")
            return False
    
    # actualizar información
    def update(self, id=None, table=None, data=None):
        if not table or not data:
            return {"error": "Table and data parameters are required."}
        
        try:
            res = (
                self.supabase
                .table(table)
                .update(data)
                .eq("id", id)
                .execute()
            )
            return {'response': 'columna actualizada'}
        except Exception as e:
            print("\nError al insertar datos en la base de datos: ", str(e), "\n")

    # Actualizar una columna específica
    def upsert(self, table=None, data=None):
        if not table or not data:
            return {"error": "Table and data parameters are required."}
        
        try:
            res = (
                self.supabase.table(table)
                .upsert(data)
                .execute()
            )
            return {'response': 'columna actualizada'}
        except Exception as e:
            print("\nError al actualizar datos en la base de datos: ", str(e), "\n")

    # Eliminar datos de la tabla
    def delete(self, table=None, product_id=None):
        if not table:
            return {"error": "Table and data parameters are required."}
        
        try:
            res = (
                self.supabase
                .table(table)
                .delete()
                .eq("id", product_id)
                .execute()
            )
            return {'response': 'Se elimino correctamente los datos'}
        except Exception as e:
            print("\nError al eliminar datos en la base de datos: ", str(e), "\n")