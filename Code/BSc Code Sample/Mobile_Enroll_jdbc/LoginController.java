package Mobile_Enroll_jdbc;

import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.io.PrintWriter;

@WebServlet(name = "/LoginController")
public class LoginController extends HttpServlet {
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {


        String pw=request.getParameter("password4");
        PrintWriter out = response.getWriter();

        if( pw.equals("admin"))
        {
            response.sendRedirect("paper.jsp");
            return;
        }
        else
        {
            response.sendRedirect("Mobile_Enroll.jsp");
            out.println("<html><body><center>Incorrect password" +
                    "<br/>" + "Try again with valied keys .... !!"+
                    "<center></body></html>");


        }

    }
}
