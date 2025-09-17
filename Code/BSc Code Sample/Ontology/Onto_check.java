package Ontology;

    import org.apache.commons.io.output.ByteArrayOutputStream;
    import org.apache.jena.rdf.model.Model;
    import org.apache.jena.query.*;
    import org.apache.jena.util.FileManager;

    import javax.servlet.http.HttpSession;
    import java.io.PrintStream;
    import java.io.UnsupportedEncodingException;

public class  Onto_check{
        public static void main(String[] args) {

            sparqltest();
            sparqltest_io();

        }


        private static void sparqltest()
        {

            FileManager.get().addLocatorClassLoader(Onto_check.class.getClassLoader());
            Model model= FileManager.get().loadModel("C:\\Users\\PC\\IdeaProjects\\OnlineExam\\src\\main\\java\\Job_Details.owl");
                        System.out.println(" Successfully Connected...");
            String queryString=
                    "PREFIX Questiongeneration: <localhost:8080/Questiongeneration.owl/#>" +
                    "SELECT ?Question   ?Answer_1  ?Answer_2 ?Answer_3 ?Answer_4  ?Level ?Language ?Correct_Answer " +
                    "WHERE {  " +
                            "?Q Questiongeneration:Language  ?Language." +
                            "?Q Questiongeneration:Question  ?Question." +
                            "?Q Questiongeneration:Answer_1  ?Answer_1." +
                            " ?Q Questiongeneration:Answer_2  ?Answer_2." +
                            "?Q Questiongeneration:Answer_3  ?Answer_3." +
                            "?Q Questiongeneration:Answer_4  ?Answer_4." +
                            "?Q Questiongeneration:Level  ?Level." +
                            "?Q Questiongeneration:Correct_Answer  ?Correct_Answer."+
                            "FILTER regex(?Level, \"High\")"+
                            "FILTER regex(?Language, \"Anroid\")"+

                            "}" ;

            Query query= QueryFactory.create(queryString); // sparql query is stored as queryString variable.create sparql query from given string
                                                            //make a copy of the query and store it in a query variable.
            QueryExecution qexec=QueryExecutionFactory.create(query, model); //Create a QueryExecution to execute over the Model

            try {
                ResultSet rs = qexec.execSelect();                  //Execute a SELECT query
                // ResultSet - Results from a query in a table-like manner for SELECT queries. Each row corresponds to a set of bindings which fulfil the conditions of the query. Access to the results is by variable name

                for ( ; rs.hasNext() ; )         // Is there another results
                {
                    ByteArrayOutputStream baos = new ByteArrayOutputStream();   // This class implements an output stream in which the data is written into a byte array. The buffer automatically grows as data is written to it. The data can be retrieved using toByteArray() and toString().
                                                                                //ByteArrayOutputStream is used as a buffer.

                    PrintStream ps = new PrintStream(baos);

                    ResultSetFormatter.out(ps, rs, query);                      //output a resultSet in a text formatter.//outputStream,resultset,copy of query.

                    String queryOutput = null;
                  try {
                       queryOutput = new String(baos.toByteArray(), "UTF-8");    //The toByteArray() method returns a byte array containing the two’s-complement representation of this BigInteger.

                   } catch (UnsupportedEncodingException e) {
                        e.printStackTrace();
                 }

                 System.out.println(queryOutput);

                }
            }
            finally {
                qexec.close();
            }


        }


    private static void sparqltest_io()
    {

        FileManager.get().addLocatorClassLoader(Onto_check.class.getClassLoader());
        Model model= FileManager.get().loadModel("C:\\Users\\PC\\IdeaProjects\\OnlineExam\\src\\main\\java\\Job_Details.owl");
        System.out.println(" Successfully Connected...");
        String queryString_io=
                "PREFIX Questiongeneration: <localhost:8080/Questiongeneration.owl/#>" +
                        "SELECT ?Question   ?Answer_1  ?Answer_2 ?Answer_3 ?Answer_4  ?Level ?Language ?Correct_Answer " +
                        "WHERE {  " +
                        "?Q Questiongeneration:Language  ?Language." +
                        "?Q Questiongeneration:Question  ?Question." +
                        "?Q Questiongeneration:Answer_1  ?Answer_1." +
                        " ?Q Questiongeneration:Answer_2  ?Answer_2." +
                        "?Q Questiongeneration:Answer_3  ?Answer_3." +
                        "?Q Questiongeneration:Answer_4  ?Answer_4." +
                        "?Q Questiongeneration:Level  ?Level." +
                        "?Q Questiongeneration:Correct_Answer  ?Correct_Answer." +
                        "FILTER regex(?Level, \"High\")"+
                        "FILTER regex(?Language, \"Ionic\")"+
                        "}" ;

        Query query= QueryFactory.create(queryString_io); // sparql query is stored as queryString variable.create sparql query from given string
        //make a copy of the query and store it in a query variable.
        QueryExecution qexec=QueryExecutionFactory.create(query, model); //Create a QueryExecution to execute over the Model

        try {
            ResultSet rs = qexec.execSelect();                  //Execute a SELECT query
            // ResultSet - Results from a query in a table-like manner for SELECT queries. Each row corresponds to a set of bindings which fulfil the conditions of the query. Access to the results is by variable name

            for ( ; rs.hasNext() ; )         // Is there another results
            {
                ByteArrayOutputStream baos = new ByteArrayOutputStream();   // This class implements an output stream in which the data is written into a byte array. The buffer automatically grows as data is written to it. The data can be retrieved using toByteArray() and toString().
                //ByteArrayOutputStream is used as a buffer.

                PrintStream ps = new PrintStream(baos);

                ResultSetFormatter.out(ps, rs, query);                      //output a resultSet in a text formatter.//outputStream,resultset,copy of query.

                String queryOutput = null;
                try {
                    queryOutput = new String(baos.toByteArray(), "UTF-8");    //The toByteArray() method returns a byte array containing the two’s-complement representation of this BigInteger.

                } catch (UnsupportedEncodingException e) {
                    e.printStackTrace();
                }

                System.out.println(queryOutput);

            }
        }
        finally {
            qexec.close();
        }


    }
}
