package Ontology;

import org.apache.jena.query.*;
import org.apache.jena.rdf.model.Literal;
import org.apache.jena.rdf.model.Model;
import org.apache.jena.util.FileManager;


public class Main {



    public static void main(String args[])
    {

       /* FileManager.get().addLocatorClassLoader(Main.class.getClassLoader());
        Model model = FileManager.get().loadModel("C:\\Users\\PC\\IdeaProjects\\OnlineExam\\src\\main\\java\\Job_Details.owl");
        model.write(System.out,"RDF/XML"); */

        sparqlTest();

       }

    private static void sparqlTest() {
        FileManager.get().addLocatorClassLoader(Main.class.getClassLoader());
        Model model = FileManager.get().loadModel("C:\\Users\\PC\\IdeaProjects\\OnlineExam\\src\\main\\java\\Job_Details.owl");
        //   model.write(System.out,"RDF/JSON");
        String queryString =
                "PREFIX Questiongeneration: <localhost:8080/Questiongeneration.owl/#>" +
                        "SELECT ?Question ?Answer_1 ?Answer_2 ?Answer_3 ?Answer_4  " +
                        "WHERE { " + "?Q Questiongeneration:Question  ?Question." +
                        "?Q Questiongeneration:Answer_1  ?Answer_1." +
                        " ?Q Questiongeneration:Answer_2  ?Answer_2." +
                        "?Q Questiongeneration:Answer_3  ?Answer_3." +
                        "?Q Questiongeneration:Answer_4  ?Answer_4." +
                        "}" ;





        Query query = QueryFactory.create(queryString);
        QueryExecution qexec = QueryExecutionFactory.create(query, model);
        try {

            //String question1 = request.getParameter("textarea1");
            // String qu;

            ResultSet results = qexec.execSelect();
            while (results.hasNext()) {
                QuerySolution soln = results.nextSolution();
                Literal qu1 = soln.getLiteral("Question");
                //request.setAttribute("textarea1",qu1);
                System.out.println(qu1);
                Literal Ans_1 = soln.getLiteral("Answer_1");
                // request.setAttribute("m",Ans_1);
                System.out.println(Ans_1);

                Literal Ans_2 = soln.getLiteral("Answer_2");
                // request.setAttribute("f",Ans_2);
                System.out.println(Ans_2);
                Literal Ans_3 = soln.getLiteral("Answer_3");
                System.out.println(Ans_3);
                //  request.setAttribute("o",Ans_3);
                Literal Ans_4 = soln.getLiteral("Answer_4");
                System.out.println(Ans_4);
                // request.setAttribute("c",Ans_4);
                Literal stage = soln.getLiteral("Level");
                System.out.println(stage);

            }


        } finally {
            qexec.close();
        }

    }


}
