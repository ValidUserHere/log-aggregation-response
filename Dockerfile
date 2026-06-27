FROM ubuntu:22.04
RUN apt-get update && apt-get install -y openssh-server rsyslog sudo
RUN mkdir /var/run/sshd
RUN useradd -m -s /bin/bash fakeuser && echo 'fakeuser:wrongpass' | chpasswd
RUN echo 'PasswordAuthentication yes' >> /etc/ssh/sshd_config
EXPOSE 22
CMD rsyslog && /usr/sbin/sshd -D
FROM ubuntu:22.04
RUN apt-get update && apt-get install -y openssh-server sudo
RUN mkdir /var/run/sshd
RUN useradd -m -s /bin/bash fakeuser && echo 'fakeuser:wrongpass' | chpasswd
RUN echo 'PasswordAuthentication yes' >> /etc/ssh/sshd_config
EXPOSE 22
CMD ["/usr/sbin/sshd", "-D", "-e"]
