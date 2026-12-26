ch15_3 download add photo on out15_3
Visit www.xzw.com, SSL error occur when try to use request.
This error occurs because www.xzw.com uses an older TLS renegotiation protocol that OpenSSL 3.0+ (bundled with modern Python versions) blocks by default for security reasons. 
You can fix this by creating a custom requests adapter that enables the OP_LEGACY_SERVER_CONNECT SSL option.
