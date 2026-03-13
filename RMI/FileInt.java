import java.rmi.*;

public interface FileInt extends Remote{
 byte[] getFile() throws RemoteException;
}