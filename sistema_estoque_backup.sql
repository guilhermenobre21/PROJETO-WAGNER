--
-- PostgreSQL database dump
--

\restrict HEtCWndBQETadNVr4Z4W5wl6CjY6QYyhpcMTNyZfOUPdZDyXeT3ajIz2qak2e9T

-- Dumped from database version 14.24
-- Dumped by pg_dump version 14.24

-- Started on 2026-12-01 13:40:42

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 212 (class 1259 OID 16532)
-- Name: produtos; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.produtos (
    id integer NOT NULL,
    nome character varying(100) NOT NULL,
    descricao text,
    quantidade integer DEFAULT 0 NOT NULL,
    preco numeric(10,2) NOT NULL,
    usuario_id integer NOT NULL,
    CONSTRAINT produtos_preco_check CHECK ((preco >= (0)::numeric)),
    CONSTRAINT produtos_quantidade_check CHECK ((quantidade >= 0))
);


ALTER TABLE public.produtos OWNER TO postgres;

--
-- TOC entry 211 (class 1259 OID 16531)
-- Name: produtos_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.produtos_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.produtos_id_seq OWNER TO postgres;

--
-- TOC entry 3329 (class 0 OID 0)
-- Dependencies: 211
-- Name: produtos_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.produtos_id_seq OWNED BY public.produtos.id;


--
-- TOC entry 210 (class 1259 OID 16521)
-- Name: usuarios; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.usuarios (
    id integer NOT NULL,
    nome character varying(100) NOT NULL,
    email character varying(150) NOT NULL,
    senha_hash character varying(255) NOT NULL
);


ALTER TABLE public.usuarios OWNER TO postgres;

--
-- TOC entry 209 (class 1259 OID 16520)
-- Name: usuarios_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.usuarios_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.usuarios_id_seq OWNER TO postgres;

--
-- TOC entry 3330 (class 0 OID 0)
-- Dependencies: 209
-- Name: usuarios_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.usuarios_id_seq OWNED BY public.usuarios.id;


--
-- TOC entry 3170 (class 2604 OID 16535)
-- Name: produtos id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.produtos ALTER COLUMN id SET DEFAULT nextval('public.produtos_id_seq'::regclass);


--
-- TOC entry 3169 (class 2604 OID 16524)
-- Name: usuarios id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.usuarios ALTER COLUMN id SET DEFAULT nextval('public.usuarios_id_seq'::regclass);


--
-- TOC entry 3323 (class 0 OID 16532)
-- Dependencies: 212
-- Data for Name: produtos; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.produtos (id, nome, descricao, quantidade, preco, usuario_id) FROM stdin;
7	Notebook	Notebook para escritório	10	3500.00	1
8	Mouse	Mouse sem fio	25	80.00	1
9	Teclado	Teclado USB	15	120.00	1
10	iphone	bom	2	4000.00	1
11	sansung	otimo	10	2000.00	1
12	tablet	ab	5	2000.00	1
13	tablet	bom	20	3000.00	1
14	celular	bom	10	2000.00	1
15	ipad	bom	2	6000.00	1
16	121	ipad	2	2000.00	1
17	iphone	bom	2	2000.00	7
\.


--
-- TOC entry 3321 (class 0 OID 16521)
-- Dependencies: 210
-- Data for Name: usuarios; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.usuarios (id, nome, email, senha_hash) FROM stdin;
1	Administrador	admin@email.com	hash_teste_123
2	anatoly	ana@gma.com	$2b$12$vONMiYWGNK2uZtSPR6Gdheaa3iwlXgsyud0gVm5bIkM5PdJoF8BsG
3	ana	ana@gmail.com	$2b$12$knPMsY5vCbnaUcthPRgVOu8far7DqSTS4zg50w4gw0wDCoOIYuKQ6
6	alan@123	alan	$2b$12$gA8U8fibbGvD3RnKlXPGEO2ZjRmZlhVYvaqj7GjVKWYaQyxvhrfPa
7	ana	ana123@gmail.com	$2b$12$Nt8GPGrEmGjieIFjZM86jeehh9y8pCOsCY6qiKQBPAsDg0AGHJuY6
\.


--
-- TOC entry 3331 (class 0 OID 0)
-- Dependencies: 211
-- Name: produtos_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.produtos_id_seq', 17, true);


--
-- TOC entry 3332 (class 0 OID 0)
-- Dependencies: 209
-- Name: usuarios_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.usuarios_id_seq', 7, true);


--
-- TOC entry 3179 (class 2606 OID 16542)
-- Name: produtos produtos_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.produtos
    ADD CONSTRAINT produtos_pkey PRIMARY KEY (id);


--
-- TOC entry 3175 (class 2606 OID 16530)
-- Name: usuarios usuarios_email_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.usuarios
    ADD CONSTRAINT usuarios_email_key UNIQUE (email);


--
-- TOC entry 3177 (class 2606 OID 16528)
-- Name: usuarios usuarios_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.usuarios
    ADD CONSTRAINT usuarios_pkey PRIMARY KEY (id);


--
-- TOC entry 3180 (class 2606 OID 16543)
-- Name: produtos produtos_usuario_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.produtos
    ADD CONSTRAINT produtos_usuario_id_fkey FOREIGN KEY (usuario_id) REFERENCES public.usuarios(id) ON DELETE CASCADE;


-- Completed on 2026-12-01 13:40:43

--
-- PostgreSQL database dump complete
--

\unrestrict HEtCWndBQETadNVr4Z4W5wl6CjY6QYyhpcMTNyZfOUPdZDyXeT3ajIz2qak2e9T

