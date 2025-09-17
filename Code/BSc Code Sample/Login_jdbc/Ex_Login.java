package Login_jdbc;

import javax.servlet.RequestDispatcher;
import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.io.PrintWriter;
import java.sql.*;

@WebServlet(name = "/Ex_Login")
public class Ex_Login extends HttpServlet {
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {

        try{


            String username = request.getParameter("uname");
            String password = request.getParameter("pword1");
            String dbName = null;
            String dbPassword = null;

            String sql = "select * from registration where username=? and password=?";
            Class.forName("com.mysql.jdbc.Driver");
            Connection conn = DriverManager.getConnection("jdbc:mysql://localhost:3306/exam","root","");
            PreparedStatement ps = conn.prepareStatement(sql);
            ps.setString(1,username);
            ps.setString(2,password);
            ResultSet rs = ps.executeQuery();
            PrintWriter out = response.getWriter();
            while (rs.next())
            {
                dbName = rs.getString(2);
                dbPassword = rs.getString("Password");
            }
            if(username.equals(dbName) && password.equals(dbPassword))
            {
                out.println("<html><body><center>You have Successfully Login</center></body></html>");
                RequestDispatcher rd = request.getRequestDispatcher("Examine_Welcome_Page.jsp");
                rd.include(request,response);

            }
            else
            {
                out.println("<html><body><center>Incorrect username or password" +
                        "<br/>" + "Try again with valied keys .... !!"+
                        "<center></body></html>");

                RequestDispatcher rd = request.getRequestDispatcher("Login.jsp");
                rd.include(request,response);
            }

            }catch (ClassNotFoundException e){

            e.printStackTrace();

        } catch (SQLException e) {
            e.printStackTrace();
        }

    }


}
