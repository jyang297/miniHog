FROM node:20-alpine

WORKDIR /app

COPY package.json ./
RUN npm install

COPY next-env.d.ts next.config.mjs tsconfig.json ./
COPY src ./src

CMD ["npm", "run", "dev", "--", "-H", "0.0.0.0"]
