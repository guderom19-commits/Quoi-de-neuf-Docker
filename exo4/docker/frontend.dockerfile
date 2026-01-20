FROM nginx:alpine

COPY frontend/src/index.html.template /usr/share/nginx/html/index.html.template
COPY frontend/etc/99-envsubst.sh /docker-entrypoint.d/99-envsubst.sh

RUN chmod +x /docker-entrypoint.d/99-envsubst.sh

EXPOSE 80
