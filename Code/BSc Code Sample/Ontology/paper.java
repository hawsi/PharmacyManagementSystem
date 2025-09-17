//package Ontology;
//
//import org.apache.commons.io.output.ByteArrayOutputStream;
//import org.apache.jena.query.*;
//import org.apache.jena.rdf.model.Model;
//import org.apache.jena.util.FileManager;
//
//import javax.servlet.RequestDispatcher;
//import javax.servlet.ServletException;
//import javax.servlet.annotation.WebServlet;
//import javax.servlet.http.HttpServlet;
//import javax.servlet.http.HttpServletRequest;
//import javax.servlet.http.HttpServletResponse;
//import javax.servlet.http.HttpSession;
//import java.io.IOException;
//import java.io.PrintStream;
//import java.io.PrintWriter;
//import java.io.UnsupportedEncodingException;
//
//@WebServlet(name = "/paper")
//public class paper extends HttpServlet {
//    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException, UnsupportedEncodingException {
//
//        FileManager.get().addLocatorClassLoader(Onto_check.class.getClassLoader());
//        Model model= FileManager.get().loadModel("C:\\Users\\PC\\IdeaProjects\\OnlineExam\\src\\main\\java\\Job_Details.owl");
//        System.out.println(" Successfully Connected...");
//        String queryString=
//                "PREFIX Questiongeneration: <localhost:8080/Questiongeneration.owl/#>" +
//                        "SELECT ?Question   ?Answer_1  ?Answer_2 ?Answer_3 ?Answer_4  ?Level " +
//                        "WHERE {  ?Q Questiongeneration:Question  ?Question." +
//                        "?Q Questiongeneration:Answer_1  ?Answer_1." +
//                        " ?Q Questiongeneration:Answer_2  ?Answer_2." +
//                        "?Q Questiongeneration:Answer_3  ?Answer_3." +
//                        "?Q Questiongeneration:Answer_4  ?Answer_4." +
//                        "?Q Questiongeneration:Level  ?Level." +
//                        "FILTER regex(?Level, \"High\")"+
//                        "}" ;
//
//        Query query= QueryFactory.create(queryString);
//
//
//        QueryExecution qexec=QueryExecutionFactory.create(query, model);
//
//        try {
//            ResultSet rs = qexec.execSelect();
//            PrintWriter out = response.getWriter();
//
//            for ( ; rs.hasNext() ; )
//            {
//                for (int i = 0; i<4;i++)
//                {
//
//              out.println("<input type=\"radio\" name=\"row\" value=\"<%=i %>\">");
//
//                }
//
//
//
//
//
//
//
//
//            }
//        } finally {
//            qexec.close();
//        }
//
//
//    }
//
//    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
//
//    }
//}
