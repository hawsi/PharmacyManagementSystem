package Reg_jdbc;

import javax.servlet.RequestDispatcher;
import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.io.PrintWriter;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.SQLException;

@WebServlet(name = "/Registration")
public class Registration extends HttpServlet {
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {

        try{
            String username = request.getParameter("uname");
            String password = request.getParameter("pword1");
            String re_password = request.getParameter("pword2");
            String sql = "insert into registration(UserName,Password,Re_Password) values (?,?,?)";
            Class.forName("com.mysql.jdbc.Driver");
            Connection conn = DriverManager.getConnection("jdbc:mysql://localhost:3306/exam","root","");
            PreparedStatement ps = conn.prepareStatement(sql);
            ps.setString(1,username);
            ps.setString(2,password);
            ps.setString(3,re_password);
            ps.executeUpdate();
            PrintWriter out = response.getWriter();
            out.println("<html><body><center>You have Successfully Registered</center></body></html>");
            RequestDispatcher rd = request.getRequestDispatcher("Login.jsp");
            rd.include(request,response);

            }catch (ClassNotFoundException e){

            e.printStackTrace();

        } catch (SQLException e) {
            e.printStackTrace();
        }

    }


}
