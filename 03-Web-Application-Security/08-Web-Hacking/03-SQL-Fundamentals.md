# SQL Fundamentals

## Introduction

<div><h3><span>Introduction</span></h3><p>Cyber security is a broad topic that covers a wide range of subjects, but few of those are as ubiquitous as databases. Whether you’re working on securing a web application, working in a SOC and using a SIEM, configuring user authentication/access control, or using malware analysis/threat detection tools (the list goes on), you will in some way be relying on databases. For example, on the offensive side of security, it can help us better understand SQL vulnerabilities, such as SQL injections, and create queries that help us tamper or retrieve data within a compromised service. On the other hand, on the defensive side, it can help us navigate through databases and find suspicious activity or relevant information; it can also help us better protect a service by implementing restrictions when needed.</p><p>Because databases are ubiquitous, it is important to understand them, and this room will be your first step in that direction. We’ll go through the basics of databases, covering key terms, concepts and different types before getting to grips with SQL.</p><p><iframe allow="autoplay" allowfullscreen="" src="https://rive.app/s/NEh_hgeO8UGEY0x-gLJYoQ/embed"></iframe></p><h3><span>Room Prerequisites</span></h3><ul></ul><p><span>This room has been written specifically for beginners. Because of this, users with little to no IT experience will be able to follow this room without the need to complete any of our material beforehand. However, having the </span><a href="#">Linux Fundamentals</a><span> down would prove helpful.</span><br/></p><ul></ul><h3><span>Learning Objectives</span></h3><ul><li>Understand what databases are, as well as key terms and concepts</li><li>Understand the different types of databases </li><li>Understand what SQL is</li><li>Understand and be able to use SQL CRUD Operations</li><li>Understand and be able to use SQL Clauses Operations</li><li>Understand and be able to use SQL Operations</li><li>Understand and be able to use SQL Operators</li><li>Understand and be able to use SQL Functions</li></ul></div>

## Databases 101

<div><h2><span>Introducing Databases</span></h2><p>Okay, so you’ve been told just how important they are. Now, it's time to understand what they are in the first place. As mentioned in the introduction, databases are so ubiquitous that you very likely interact with systems that are using them. Databases are an organised collection of structured information or data that is easily accessible and can be manipulated or analysed. That data can take many forms, such as user authentication data (such as usernames and passwords), which are stored and checked against when authenticating into an application or site (like CyberLab, for example), user-generated data on social media (Like Instagram and Facebook) where data such as user posts, comments, likes etc are collected and stored, as well as information such as watch history which is stored by streaming services such as Netflix and used to generate recommendations. </p><p>I’m sure you get the point: databases are used extensively and can contain many different things. It’s not just massive-scale businesses that use databases. Smaller-scale businesses, when setting up, will almost certainly have to configure a database to store their data. Speaking of kinds of databases, let’s take a look now at what those are.<br/></p><br/><h3><span>Different Types of Databases</span></h3><p>Now it makes sense that something is used by so many and for (relatively) so long that there would be multiple types of implementations. There are quite a few different types of databases that can be built, but for this introductory room, we are going to focus on the two primary types: <b>relational databases</b> (aka SQL) vs <b>non-relational databases</b> (aka NoSQL). <br/></p><p><img alt="An illustration comparing relational and non-relational databases. On the left, a relational database is shown with structured tables, rows, and columns, connected by relationships between tables. On the right, a non-relational database is depicted with flexible, unstructured data stored in formats like key-value pairs, documents, or collections, with no defined relationships between data points. The relational database emphasizes structured organization and data relationships, while the non-relational database highlights flexibility and scalability for diverse data types." src="https://cdn-images.tryhackme.com/user-uploads/66c513e4445cb5649e636a36/room-content/66c513e4445cb5649e636a36-1727686858009.png"/></p><p><b>Relational databases:</b> Store structured data, meaning the data inserted into this database follows a structure. For example, the data collected on a user consists of first_name, last_name, email_address, username and password. When a new user joins, an entry is made in the database following this structure. This structured data is stored in rows and columns in a table (all of which will be covered shortly); relationships can then be made between two or more tables (for example, user and order_history), hence the term relational databases.</p><p><b>Non-relational databases: </b>Instead of storing data the above way, store data in a non-tabular format. For example, if documents are being scanned, which can contain varying types and quantities of data, and are stored in a database that calls for a non-tabular format. Here is an example of what that might look like: </p><p></p><div class="code-block-shell"><pre class="language-bash"><code class="language-bash"><span class="token punctuation">{</span>
    _id: ObjectId<span class="token punctuation">(</span><span class="token string">"4556712cd2b2397ce1b47661"</span><span class="token punctuation">)</span>,
    name: <span class="token punctuation">{</span> first: <span class="token string">"Thomas"</span>, last: <span class="token string">"Anderson"</span><span class="token punctuation">}</span>,
    date_of_birth: new Date<span class="token punctuation">(</span><span class="token string">'Sep 2, 1964'</span><span class="token punctuation">)</span>,
    occupation: <span class="token punctuation">[</span><span class="token string">"The One"</span><span class="token punctuation">]</span>,
    steps_taken <span class="token builtin class-name">:</span> NumberLong<span class="token punctuation">(</span><span class="token number">4738947387743977493</span><span class="token punctuation">)</span><span class="token punctuation">}</span></code></pre></div><p></p><p><font><span>In terms of what database should be chosen, it always comes down to the context in which the database is going to be used. </span></font>Relational databases are often used when the data being stored is reliably going to be received in a consistent format, where accuracy is important, such as when processing e-commerce transactions.<font><span> Non-relational databases, on the other hand, are better used when the data being received can vary greatly in its format but need to be collected and organised in the same place, such as social media platforms collecting user-generated content.</span></font><br/></p><h3><span>Tables, Rows and Columns</span></h3><p>Now that we’ve defined the two primary types of databases, we’ll focus on relational databases. We’ll start by explaining <b>tables</b>, <b>rows</b>, and <b>columns</b>. All data stored in a relational database will be stored in a <b>table</b>; for example, a collection of books in stock at a bookstore might be stored in a table named “Books”. <br/></p><p><img alt="An illustration of a database table with rows and columns. The table has labeled columns at the top representing different data fields, such as 'ID', 'Name', and 'Published Date'. Each row below the headers contains data entries corresponding to these columns, forming individual records. The structure emphasizes how data is organized in a grid-like format, with each row representing a record and each column representing a specific attribute of the data." src="https://cdn-images.tryhackme.com/user-uploads/66c513e4445cb5649e636a36/room-content/66c513e4445cb5649e636a36-1727686918382.png"/></p><p>When creating this table, you would need to define what pieces of information are needed to define a book record, for example, “id”, “Name”, and “Published_date”. These would then be your <b>columns</b>; when these columns are being defined, you would also define what data type this column should contain; if an attempt is made to insert a record into a database where the data type does not match, it is rejected. The data types that can be defined can vary depending on what database you are using, but the core data types used by all include Strings (a collection of words and characters), Integers (numbers), floats/decimals (numbers with a decimal point) and Times/Dates. </p><p>Once a table has been created with the columns defined, the first record would be inserted into the database, for example, a book named “Android Security Internals” with an id of “1” and a publication date of “2014-10-14”. Once inserted, this record would be represented as a <b>row</b>.</p><h3><span>Primary and Foreign Keys</span></h3><p>Once a table has been defined and populated, more data may need to be stored. For instance, we want to create a table named “Authors” that stores the authors of the books sold in the store. Here is a very clear example of a relationship. A book (stored in the Books table) is written by an author (stored in the Authors table). If we wanted to query for a book in our story but also have the author of that book returned, our data would need to be related somehow; we do this with keys. There are two types of <b>keys</b>:</p><p><img alt="An illustration comparing a Primary Key and a Foreign Key in database tables. On the left, a table is shown with a highlighted column labeled 'Primary Key,' which uniquely identifies each record in that table. On the right, another table is displayed with a highlighted column labeled 'Foreign Key,' which references the Primary Key from the first table. Arrows connect the Foreign Key to the Primary Key, emphasizing the relationship between the two tables, where the Foreign Key enforces referential integrity by linking related data across tables." src="https://cdn-images.tryhackme.com/user-uploads/66c513e4445cb5649e636a36/room-content/66c513e4445cb5649e636a36-1727686918373.png"/></p><p><b>Primary Keys</b>: A primary key is used to ensure that the data collected in a certain column is unique. That is, there needs to be a way to identify each record stored in a table, a value unique to that record and is not repeated by any other record in that table. Think about matriculation numbers in a university; these are numbers assigned to a student so they can be uniquely identified in records (as sometimes students can have the same name). A column has to be chosen in each table as a primary key; in our example, “id” would make the most sense as an id has been uniquely created for each book where, as books can have the same publication date or (in rarer cases) book title. Note that there can only be one primary key column in a table.</p><p><b>Foreign Keys</b>: A foreign key is a column (or columns) in a table that also exists in another table within the database, and therefore provides a link between the two tables. In our example, think about adding an “author_id” field to our “Books” table; this would then act as a foreign key because the author_id in our Books table corresponds to the “id” column in the author table. Foreign keys are what allow the relationships between different tables in relational databases. Note that there can be more than one foreign key column in a table.</p></div>

## SQL

<div><h2><span>What is SQL?</span></h2><p></p><p>Now, all of this theoretically sounds great, but in practice, how do databases work? How would you go and make your first table and populate it with data? What would you use? Databases are usually controlled using a Database Management System (DBMS). Serving as an interface between the end user and the database, a DBMS is a software program that allows users to retrieve, update and manage the data being stored. Some examples of DBMSs include MySQL, MongoDB, Oracle Database and Maria DB. </p><p><img alt="An illustration introducing SQL with databases. The image shows a central database icon connected to multiple tables, each with rows and columns representing data." src="https://cdn-images.tryhackme.com/user-uploads/66c513e4445cb5649e636a36/room-content/66c513e4445cb5649e636a36-1727687095405.png"/></p><p><span>The interaction between the end user and the database can be done using SQL (Structured Query Language). SQL is a programming language that can be used to query, define and manipulate the data stored in a relational database. </span></p><h2><span>The Benefits of SQL and Relational Databases</span></h2><p>SQL is almost as ubiquitous as databases themselves, and for good reason. Here are some of the benefits of learning and using SQL:</p><ul><li><strong>Fast: </strong>Relational databases, the kind SQL is designed for, can return massive amounts of data almost instantly thanks to indexing and optimized query processing.</li><li><strong>Easy to learn: </strong>Unlike many programming languages, SQL uses English-like syntax, which makes it much easier to pick up. Its readability lets users focus on learning its functions and structure.</li><li><strong>Reliable: </strong>Relational databases help ensure data accuracy by enforcing a strict structure that data must fit before it can be inserted.</li><li><strong>Flexible: </strong>SQL offers a wide range of querying capabilities, allowing users to perform large-scale data analysis efficiently.</li></ul><p><span>Getting Hands ON</span></p><p></p><p><img alt="An illustration of a laptop displaying a terminal window used to access and interact with an SQL database." src="https://cdn-images.tryhackme.com/user-uploads/66c513e4445cb5649e636a36/room-content/66c513e4445cb5649e636a36-1727687461547.png"/></p><p>Now that we’ve covered what SQL is, it’s time to get hands-on and start using it yourself! Click the green "Start Lab Machine" button. The machine will start in Split-Screen view. In case the VM is not visible, use the blue Show Split View button at the top of the page. Once the machine has finished booting up, open the terminal and run the following command:</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Setting up MySQL</div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash">mysql <span class="token parameter variable">-u</span> root <span class="token parameter variable">-p</span></span></span></code></pre></div></div><p>Once prompted for the password, enter:</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Setting up MySQL</div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash">CyberLab</span></span></code></pre></div></div><p>The output should look as follows:</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Setting up MySQL</div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash">mysql <span class="token parameter variable">-u</span> root <span class="token parameter variable">-p</span></span></span><span class="token output">Enter password: 
Welcome to the MySQL monitor.  Commands end with ; or \g.
Your MySQL connection id is 8
Server version: 8.0.39-0ubuntu0.20.04.1 (Ubuntu)

Copyright (c) 2000, 2024, Oracle and/or its affiliates.

Oracle is a registered trademark of Oracle Corporation and/or its
affiliates. Other names may be trademarks of their respective
owners.

Type 'help;' or '\h' for help. Type '\c' to clear the current input statement.

mysql&gt; </span></code></pre></div></div><p>With that covered, you are ready to start using (and learning) SQL!</p></div>

## Database and Table Statements

<div><h2><span>Time to Learn</span></h2><h2><span><span><span>Now, the fun part! It's time to start learning SQL and how to use it to interact with databases. In this task, we’re going to start by learning to use database and table statements. After all, it’s these statements we need to initially create our databases/tables and get started. </span><br/></span></span></h2><h2><span>Database Statements</span></h2><h3><span><strong>CREATE DATABASE</strong></span></h3><p></p><p><span>If a new database is needed, the first step you would take is to create it. This can be done in SQL using the </span><code>CREATE DATABASE</code><span> statement. This would be done using the following syntax:</span></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; CREATE DATABASE database_name;</span></span></code></pre></div></div><p><span>Run the following command to create a database named </span><code>thm_bookmarket_db</code><span>:</span></p><p></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; CREATE DATABASE thm_bookmarket_db;</span></span></code></pre></div></div><p></p><div><h3><span><strong>SHOW DATABASES</strong></span></h3><h3><span><span><span>Now that we have created a database, we can view it using the </span><code><span>SHOW DATABASES</span></code><span> statement. The </span><code><span>SHOW DATABASES</span></code><span> statement will return a list of present databases. Run the statement as follows:</span></span></span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; SHOW DATABASES;</span></span></code></pre></div></div><h3><span>In the returned list, you should see the database you have just created and some databases that are included by default (mysql, information_scheme, performance_scheme and sys), which are used for various purposes that enable mysql to function. Also present are various tables needed for this lesson.</span></h3><h3><span><strong>USE DATABASE</strong></span></h3><h3><span><span><span>Once a database is created, you may want to interact with it. Before we can interact with it, we need to tell mysql which database we would like to interact with (so it knows which database to run subsequent queries against). To set the database we have just created as the active database, we would run the </span><code><span>USE</span></code><span> statement as follows (make sure to run this on your machine):</span></span></span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; USE thm_bookmarket_db;</span></span></code></pre></div></div><h3><span><strong>DROP DATABASE</strong></span></h3><h3><span><span><span>Once a database is no longer needed (maybe it was created for test purposes, or is no longer required), it can be removed using the </span><code><span>DROP</span></code><span> statement. To remove a database, we would use the following statement syntax (although, in our case, we want to keep our database, so no need to run this one yourself!):</span></span></span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; DROP database database_name;</span></span></code></pre></div></div><h2><span>Table Statements</span></h2><h3><span><span><span>Now that you can create, list, use, and remove databases, it's time to examine how we would populate those databases with tables and interact with those tables.</span></span></span></h3><h3><span><strong>CREATE TABLE</strong></span></h3><h3><span><span>Following the logic of the database statements, creating tables also uses a <code>CREATE</code> statement. Once a database is active (you have run the <code>USE</code> statement on it), a table can be created within it using the following statement syntax:</span></span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; CREATE TABLE example_table_name (
    example_column1 data_type,
    example_column2 data_type,
    example_column3 data_type
);</span></span></code></pre></div></div><h3><span>As you can see, there is a little more involved here. In the Databases 101 task, we covered how and when a table is created; it must be decided what columns will make up a record in that table, as well as what data type is expected to be contained within that column. That is what is represented by this syntax here. In the example, there are 3 example columns, but SQL supports many (over 1000). Let's try populating our <code>thm_bookmarket_db</code> with a table using the following statement:</span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; CREATE TABLE book_inventory (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    book_name VARCHAR(255) NOT NULL,
    publication_date DATE
);</span></span></code></pre></div></div><h3><span>This statement will create a table <code>book_inventory</code> with three columns: <code>book_id</code>, <code>book_name</code> and <code>publication_date</code>. <code>book_id</code> is an <code>INT</code> (Integer) as it should only ever be a number, <code>AUTO_INCREMENT</code> is present, meaning the first book inserted would be assigned book_id 1, the second book inserted would be assigned a book_id of 2, and so on. Finally, <code>book_id</code> is set as the <code>PRIMARY KEY</code> as it will be the way we uniquely identify a book record in our table (and a primary must be present in a table). </span></h3><h3><span>Book_name has the data type </span><code>VARCHAR(255)</code><span>, meaning it can use variable characters (text/numbers/punctuation) and a limit of 255 characters is set and </span><code>NOT NULL</code><span>, meaning it cannot be empty (so if someone tried to insert a record into this table but the book_name was empty it would be rejected. Publication_date is set as the data type </span><code>DATE</code><span>.</span></h3><h3><span><span><strong><span>SHOW TABLES</span></strong></span></span></h3><h3><span>Just as we can list databases using a SHOW statement, we can also list the tables in our currently active database (the database on which we last used the USE statement). Run the following command, and you should see the table you have just created:</span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; SHOW TABLES;</span></span></code></pre></div></div><h3><strong><span>DESCRIBE</span></strong></h3><h3><span>If we want to know what columns are contained within a table (and their data type), we can describe them using the <code>DESCRIBE</code> command (which can also be abbreviated to <code>DESC</code>). Describe the table you have just created using the following command:</span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; DESCRIBE book_inventory;</span></span></code></pre></div></div><h3><span>This will give you a detailed view of the table like so:</span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">DROP Syntax</div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; DESCRIBE book_inventory;
+------------------+--------------+------+-----+---------+----------------+
| Field            | Type         | Null | Key | Default | Extra          |
+------------------+--------------+------+-----+---------+----------------+
| book_id          | int          | NO   | PRI | NULL    | auto_increment |
| book_name        | varchar(255) | NO   |     | NULL    |                |
| publication_date | date         | YES  |     | NULL    |                |
+------------------+--------------+------+-----+---------+----------------+
3 rows in set (0.02 sec)</span></span></code></pre></div></div><h3><span><strong>ALTER</strong></span></h3><h3><span>Once you have created a table, there may come a time when your need for the dataset changes, and you need to alter the table. This can be done using the <code>ALTER</code> statement. Let’s now imagine that we have decided that we actually want to have a column in our book inventory that has the page count for each book. Add this to our table using the following statement:</span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; ALTER TABLE book_inventory
ADD page_count INT;</span></span></code></pre></div></div><h3><span>The <code>ALTER</code> statement can be used to make changes to a table, such as renaming columns, changing the data type in a column or removing a column. </span></h3><h3><span><strong>DROP</strong></span></h3><h3><span><span>Similar to removing a database, you can also remove tables using the <code>DROP</code> statement. We don’t need to do this, but the syntax you would use for this is:</span></span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; DROP TABLE table_name;</span></span></code></pre></div></div></div></div>

## CRUD Operations

<div><h2><span>CRUD</span></h2><p><b>CRUD</b> stands for <b>C</b>reate, <b>R</b>ead, <b>U</b>pdate, and <b>D</b>elete, which are considered the basic operations in any system that manages data.</p><p>Let's explore all these different operations when working with <b>MySQL</b>. In the next two tasks, we will be using the <b>books </b>table that is part of the database <b>thm_books</b>. We can access it with the statement <code>use thm_books;</code>.</p><h3><span>Create Operation (INSERT)</span></h3><p>The <b>Create</b> operation will create new records in a table. In MySQL, this can be achieved by using the statement <code>INSERT INTO</code>, as shown below.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; INSERT INTO books (id, name, published_date, description)
    VALUES (1, "Android Security Internals", "2014-10-14", "An In-Depth Guide to Android's Security Architecture");

Query OK, 1 row affected (0.01 sec)
</span></code></pre></div></div><br/><p>As we can observe, the <code>INSERT INTO</code> statement specifies a table, in this case, <b>books</b>, where you can add a new record; the columns <b>id</b>, <b>name</b>, <b>published_date</b>, and <b>description</b> are the records in the table. In this example, a new record with an <b>id</b> of  <b>1</b>, a <b>name</b> of <b>"Android Security Internals</b>", a <b>published_date</b> of "<b>2014-10-14</b>", and a <b>description</b> stating "<b>Android Security Internals provides a complete understanding of the security internals of Android devices</b>" was added.</p><p><b>Note:</b> This operation already exists in the database so there is no need to run the query.</p><h3><span>Read Operation (SELECT)</span></h3><p>The <b>Read</b> operation, as the name suggests, is used to read or retrieve information from a table. We can fetch a column or all columns from a table with the <code>SELECT</code> statement, as shown in the next example.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT * FROM books;
+----+----------------------------+----------------+------------------------------------------------------+
| id | name                       | published_date | description                                          |
+----+----------------------------+----------------+------------------------------------------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture |
+----+----------------------------+----------------+------------------------------------------------------+

1 row in set (0.00 sec)         
</span></code></pre></div></div><br/><p>The above output <code>SELECT</code> statement is followed by an <code>*</code> symbol indicating that all columns should be retrieved, followed by the <code>FROM</code> clause and the table name, in this case, <b>books</b>.</p><p><span>If we want to select a specific column like the <b>name</b> and <b>description</b>, we should specify them instead of the </span><code>*</code><span> symbol, as shown below.</span><br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT name, description FROM books;
+----------------------------+------------------------------------------------------+
| name                       | description                                          |
+----------------------------+------------------------------------------------------+
| Android Security Internals | An In-Depth Guide to Android's Security Architecture |
+----------------------------+------------------------------------------------------+

1 row in set (0.00 sec)         
</span></code></pre></div></div><br/><h3><span>Update Operation (UPDATE)</span></h3><p>The <b>Update</b> operation modifies an existing record within a table, and the same statement, <code>UPDATE</code>, can be used for this.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; UPDATE books
    SET description = "An In-Depth Guide to Android's Security Architecture."
    WHERE id = 1;

Query OK, 1 row affected (0.00 sec)
Rows matched: 1  Changed: 1  Warnings: 0     
</span></code></pre></div></div><br/><p>The <code>UPDATE</code> statement specifies the table, in this case, <b>books</b>, and then we can use <code>SET</code> followed by the column name we will update. The <code>WHERE</code> clause specifies which row to update when the clause is met, in this case, the one with <b>id 1</b>.</p><h3><span>Delete Operation (DELETE)</span></h3><p>The <b>delete</b> operation removes records from a table. We can achieve this with the <code>DELETE</code> statement.</p><p><b>Note: </b>There is no need to run the query. Deleting this entry will affect the rest of the examples in the upcoming tasks.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; DELETE FROM books WHERE id = 1;

Query OK, 1 row affected (0.00 sec)    
</span></code></pre></div></div><br/><p>Above, we can observe the <code>DELETE</code> statement followed by the <code>FROM</code> clause, which allows us to specify the table where the record will be removed, in this case, <b>books</b>, followed by the <code>WHERE</code> clause that indicates that it should be the one where the <b>id</b> is <b>1</b>.</p><h3><span>Summary</span></h3><p>In summary, <b>CRUD</b> operations results are fundamental for data operations and when interacting with databases. The statements associated with them are listed below.</p><ul><li><b>Create (INSERT statement)</b> - Adds a new record to the table.</li><li><b>Read (SELECT statement)</b> - Retrieves record from the table.</li><li><b>Update (UPDATE statement)</b> - Modifies existing data in the table.</li><li><b>Delete (DELETE statement)</b> - Removes record from the table.</li></ul><p>These operations enable us to effectively manage and manipulate data within a database.<br/></p></div>

## Clauses

<div><p>A clause is a part of a statement that specifies the criteria of the data being manipulated, usually by an initial statement. Clauses can help us define the type of data and how it should be retrieved or sorted. </p><p><span>In previous tasks, we already used some clauses, such as </span><code>FROM</code><span> that is used to specify the table we are accessing with our statement and </span><code>WHERE</code><span>, which specifies which records should be used.</span><br/></p><p><span>This task will focus on other clauses: </span><code>DISTINCT</code><span>, </span><code>GROUP BY</code><span>, </span><code>ORDER BY</code><span>, and </span><code>HAVING</code><span>.</span><br/></p><p>In this task, we will continue to use the <b>books</b> table that is part of the database <b>thm_books</b>. We can access it with the statement <code>use thm_books;</code>.</p><h3><span>DISTINCT Clause</span></h3><p>The <code>DISTINCT</code> clause is used to avoid duplicate records when doing a query, returning only unique values.</p><p><span>Let's use a query </span><code>SELECT * FROM books</code><span> and observe the results below.</span><br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT * FROM books;
+----+----------------------------+----------------+--------------------------------------------------------+
| id | name                       | published_date | description                                            |
+----+----------------------------+----------------+--------------------------------------------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture   |
|  2 | Bug Bounty Bootcamp        | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities |
|  3 | Car Hacker's Handbook      | 2016-02-25     | A Guide for the Penetration Tester                     |
|  4 | Designing Secure Software  | 2021-12-21     | A Guide for Developers                                 |
|  5 | Ethical Hacking            | 2021-11-02     | A Hands-on Introduction to Breaking In                 |
|  6 | Ethical Hacking            | 2021-11-02     |                                                        |
+----+----------------------------+----------------+--------------------------------------------------------+

6 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>The query's output displays all the content of the table <b>books</b>, and the record <b>Ethical Hacking</b> is displayed twice. Let's perform the query again, but this time, using the <code>DISTINCT</code> clause.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT DISTINCT name FROM books;
+----------------------------+
| name                       |
+----------------------------+
| Android Security Internals |
| Bug Bounty Bootcamp        |
| Car Hacker's Handbook      |
| Designing Secure Software  |
| Ethical Hacking            |
+----------------------------+

5 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>The output shows that only five rows are returned, and just one instance of the <b>Ethical Hacking</b> record is displayed.</p><h3><span>GROUP BY Clause</span></h3><p>The <code>GROUP BY</code> clause aggregates data from multiple records and <b>groups</b> the query results in columns. This can be helpful for aggregating functions.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT name, COUNT(*)
    FROM books
    GROUP BY name;
+----------------------------+----------+
| name                       | COUNT(*) |
+----------------------------+----------+
| Android Security Internals |        1 |
| Bug Bounty Bootcamp        |        1 |
| Car Hacker's Handbook      |        1 |
| Designing Secure Software  |        1 |
| Ethical Hacking            |        2 |
+----------------------------+----------+

5 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>In the example above, the records on the <b>book</b> table are regrouped by the result of the <code>COUNT</code> function. We already know that <b>Ethical hacking</b> is listed twice, so the total <b>count</b> is 2, placed at the end since it is <strong>grouped</strong><b> by</b> count.</p><h3><span>ORDER BY Clause</span></h3><p>The <code>ORDER BY</code> clause can be used to sort the records returned by a query in ascending or descending order. Using functions like <code>ASC</code> and <code>DESC</code> can help us to accomplish that, as shown below in the next two examples.</p><b>ASCENDING ORDER</b><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    ORDER BY published_date ASC;
+----+----------------------------+----------------+--------------------------------------------------------+
| id | name                       | published_date | description                                            |
+----+----------------------------+----------------+--------------------------------------------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture   |
|  3 | Car Hacker's Handbook      | 2016-02-25     | A Guide for the Penetration Tester                     |
|  5 | Ethical Hacking            | 2021-11-02     | A Hands-on Introduction to Breaking In                 |
|  6 | Ethical Hacking            | 2021-11-02     |                                                        |
|  2 | Bug Bounty Bootcamp        | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities |
|  4 | Designing Secure Software  | 2021-12-21     | A Guide for Developers                                 |
+----+----------------------------+----------------+--------------------------------------------------------+

6 rows in set (0.00 sec)
</span></code></pre></div></div><br/><b>DESCENDING ORDER</b><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    ORDER BY published_date DESC;
+----+----------------------------+----------------+--------------------------------------------------------+
| id | name                       | published_date | description                                            |
+----+----------------------------+----------------+--------------------------------------------------------+
|  4 | Designing Secure Software  | 2021-12-21     | A Guide for Developers                                 |
|  2 | Bug Bounty Bootcamp        | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities |
|  5 | Ethical Hacking            | 2021-11-02     | A Hands-on Introduction to Breaking In                 |
|  6 | Ethical Hacking            | 2021-11-02     |                                                        |
|  3 | Car Hacker's Handbook      | 2016-02-25     | A Guide for the Penetration Tester                     |
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture   |
+----+----------------------------+----------------+--------------------------------------------------------+

6 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>We can observe the difference when sorting by ascending order using <code>ASC</code> and in descending order using <code>DESC</code>, both using the <b>published_date</b> as reference.<br/></p><br/><h3><span>HAVING Clause</span></h3><p>The <code>HAVING</code> clause is used with other clauses to filter groups or results of records based on a condition. In the case of <code>GROUP BY</code>, it evaluates the condition to <code>TRUE</code> or <code>FALSE</code>, unlike the <code>WHERE</code> clause <code>HAVING</code> filters the results after the aggregation is performed.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT name, COUNT(*)
    FROM books
    GROUP BY name
    HAVING name LIKE '%Hack%';
+-----------------------+----------+
| name                  | COUNT(*) |
+-----------------------+----------+
| Car Hacker's Handbook |        1 |
| Ethical Hacking       |        2 |
+-----------------------+----------+

2 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>In the example above, we can observe that the query returns the books with the names  that contain the word <b>hack</b> and the proper count, as we learned before.</p></div>

## Operators

<div><p>When working with <b>SQL</b> and dealing with logic and comparisons, <b>operators</b> are our way to filter and manipulate data effectively. <span>Understanding these operators will help us to create more precise and powerful queries. </span><span>In the next two tasks, we will be using the <b>books</b> table that is part of the database</span><b>thm_books2</b><span>. We can access it with the statement</span><code>use thm_books2;</code><span>.</span></p><h2><span>Logical Operators</span></h2><p>These operators test the truth of a condition and return a boolean value of <code>TRUE</code> or <code>FALSE</code>. Let's explore some of these operators next.<br/></p><h3><span>LIKE Operator</span></h3><p>The <code>LIKE</code> operator is commonly used in conjunction with clauses like <code>WHERE</code> in order to filter for specific patterns within a column. Let's continue using our DataBase to query an example of its usage.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE description LIKE "%guide%";
+----+----------------------------+----------------+--------------------------------------------------------+--------------------+
| id | name                       | published_date | description                                            | category           |
+----+----------------------------+----------------+--------------------------------------------------------+--------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture   | Defensive Security |
|  2 | Bug Bounty Bootcamp        | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities | Offensive Security |
|  3 | Car Hacker's Handbook      | 2016-02-25     | A Guide for the Penetration Tester                     | Offensive Security |
|  4 | Designing Secure Software  | 2021-12-21     | A Guide for Developers                                 | Defensive Security |
+----+----------------------------+----------------+--------------------------------------------------------+--------------------+

4 rows in set (0.00 sec)  
</span></code></pre></div></div><br/><p>The query above returns a list of records from the books filtered, but the ones using the <code>WHERE</code> clause that contains the word guide by using the <code>LIKE</code> operator.<br/></p><h3><span>AND Operator</span></h3><p>The <code>AND</code> operator uses multiple conditions within a query and returns <code>TRUE</code> if all of them are true.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE category = "Offensive Security" AND name = "Bug Bounty Bootcamp"; 
+----+---------------------+----------------+--------------------------------------------------------+--------------------+
| id | name                | published_date | description                                            | category           |
+----+---------------------+----------------+--------------------------------------------------------+--------------------+
|  2 | Bug Bounty Bootcamp | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities | Offensive Security |
+----+---------------------+----------------+--------------------------------------------------------+--------------------+
    
1 row in set (0.00 sec)  
</span></code></pre></div></div><br/><p>The query above returns the book with the name <b>Bug Bounty Bootcamp</b>, which is under the category of <b>Offensive Security</b>.<br/></p><h3><span>OR Operator</span></h3><p>The <code>OR</code> operator combines multiple conditions within queries and returns <code>TRUE</code> if at least one of these conditions is true.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE name LIKE "%Android%" OR name LIKE "%iOS%"; 
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
| id | name                       | published_date | description                                          | category           |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture | Defensive Security |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+

1 row in set (0.00 sec)
</span></code></pre></div></div><br/><p>The query above returns books whose <b>names</b> include either <b>Android</b> or <b>IOS</b>.<br/></p><h3><span>NOT Operator</span></h3><p>The <code>NOT</code> operator reverses the value of a boolean operator, allowing us to exclude a specific condition.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE NOT description LIKE "%guide%";
+----+-----------------+----------------+----------------------------------------+--------------------+
| id | name            | published_date | description                            | category           |
+----+-----------------+----------------+----------------------------------------+--------------------+
|  5 | Ethical Hacking | 2021-11-02     | A Hands-on Introduction to Breaking In | Offensive Security |
+----+-----------------+----------------+----------------------------------------+--------------------+

1 row in set (0.00 sec)
</span></code></pre></div></div><br/><p>The query above returns results where the description does not contain the word <b>guide</b>.<br/></p><h3><span>BETWEEN Operator</span></h3><p>The <code>BETWEEN</code> operator allows us to test if a value exists within a defined <b>range</b>.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE id BETWEEN 2 AND 4;
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+
| id | name                      | published_date | description                                            | category           |
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+
|  2 | Bug Bounty Bootcamp       | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities | Offensive Security |
|  3 | Car Hacker's Handbook     | 2016-02-25     | A Guide for the Penetration Tester                     | Offensive Security |
|  4 | Designing Secure Software | 2021-12-21     | A Guide for Developers                                 | Defensive Security |
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+

3 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>The query above returns books whose <b>id</b> is <b>between 2 </b>and<b> 4</b>.</p><h2><span>Comparison Operators</span></h2><p>The comparison operators are used to compare values and check if they meet specified criteria.<br/></p><h3><span>Equal To Operator</span></h3><p>The <code>=</code> (Equal) operator compares two expressions and determines if they are equal, or it can check if a value matches another one in a specific column.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE name = "Designing Secure Software";
+----+---------------------------+----------------+------------------------+--------------------+
| id | name                      | published_date | description            | category           |
+----+---------------------------+----------------+------------------------+--------------------+
|  4 | Designing Secure Software | 2021-12-21     | A Guide for Developers | Defensive Security |
+----+---------------------------+----------------+------------------------+--------------------+

1 row in set (0.10 sec)
</span></code></pre></div></div><br/><p>The query above returns the book with the <b>exact name Designing Secure Software</b>.</p><h3><span>Not Equal To Operator</span></h3><p>The <code>!=</code> (not equal) operator compares expressions and tests if they are not equal; it also checks if a value differs from the one within a column.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE category != "Offensive Security";
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
| id | name                       | published_date | description                                          | category           |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture | Defensive Security |
|  4 | Designing Secure Software  | 2021-12-21     | A Guide for Developers                               | Defensive Security |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+

2 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>The query above returns books <b>except </b>those whose <b>category </b>is <b>Offensive Security</b>.</p><h3><span>Less Than Operator</span></h3><p>Less Than Operator</p><p>The <code>&lt; </code>(less than) operator compares if the expression with a given value is lesser than the provided one.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE published_date &lt; "2020-01-01";
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
| id | name                       | published_date | description                                          | category           |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture | Defensive Security |
|  3 | Car Hacker's Handbook      | 2016-02-25     | A Guide for the Penetration Tester                   | Offensive Security |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+

2 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>The query above returns books that were published <b>before January 1, 2020</b>.</p><h3><span>Greater Than Operator</span></h3><p>The <code>&gt;</code> (greater than) operator compares if the expression with a given value is greater than the provided one.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE published_date &gt; "2020-01-01";
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+
| id | name                      | published_date | description                                            | category           |
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+
|  2 | Bug Bounty Bootcamp       | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities | Offensive Security |
|  4 | Designing Secure Software | 2021-12-21     | A Guide for Developers                                 | Defensive Security |
|  5 | Ethical Hacking           | 2021-11-02     | A Hands-on Introduction to Breaking In                 | Offensive Security |
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+

3 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>The query above returns books published <b>after</b><b>January 1, 2020</b>.</p><h3><span>Less Than or Equal To and Greater  </span><span>Than or Equal To </span><span>Operators</span></h3><p>The <code>&lt;=</code> (Less than or equal) operator compares if the expression with a given value is less than or equal to the provided one. On the other hand, The <code>&gt;=</code> (Greater than or Equal) operator compares if the expression with a given value is greater than or equal to the provided one. Let's observe some examples of both below.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE published_date &lt;= "2021-11-15";
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
| id | name                       | published_date | description                                          | category           |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture | Defensive Security |
|  3 | Car Hacker's Handbook      | 2016-02-25     | A Guide for the Penetration Tester                   | Offensive Security |
|  5 | Ethical Hacking            | 2021-11-02     | A Hands-on Introduction to Breaking In               | Offensive Security |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+

3 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>The query above returns books <b>published on</b><b>or before</b><b>November 15, 2021</b>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE published_date &gt;= "2021-11-02";
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+
| id | name                      | published_date | description                                            | category           |
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+
|  2 | Bug Bounty Bootcamp       | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities | Offensive Security |
|  4 | Designing Secure Software | 2021-12-21     | A Guide for Developers                                 | Defensive Security |
|  5 | Ethical Hacking           | 2021-11-02     | A Hands-on Introduction to Breaking In                 | Offensive Security |
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+

3 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>The query above returns books that were <b>published on or after November 2, 2021</b>.</p></div>

## Functions

<div><p>When working with Data, functions can help us streamline queries and operations and manipulate data. Let's explore some of these functions next.</p><p><span>String Functions</span></p><p>Strings functions perform operations on a string, returning a value associated with it.</p><p><span>CONCAT() Function</span></p><p>This function is used to add two or more strings together. It is useful to combine text from different columns.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT CONCAT(name, " is a type of ", category, " book.") AS book_info FROM books;
+------------------------------------------------------------------+
| book_info                                                         |
+------------------------------------------------------------------+
| Android Security Internals is a type of Defensive Security book. |
| Bug Bounty Bootcamp is a type of Offensive Security book.        |
| Car Hacker's Handbook is a type of Offensive Security book.      |
| Designing Secure Software is a type of Defensive Security book.  |
| Ethical Hacking is a type of Offensive Security book.            |
+------------------------------------------------------------------+

5 rows in set (0.00 sec)  
</span></code></pre></div></div><br/><p>This query concatenates the <b>name</b> and <b>category</b> columns from the <b>books</b> table into a single one named <b>book_info</b>.</p><p><span>GROUP_CONCAT() Function</span></p><p>This function can help us to concatenate data from multiple rows into one field. Let's explore an example of its usage.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT category, GROUP_CONCAT(name SEPARATOR ", ") AS books
    FROM books
    GROUP BY category;
+--------------------+-------------------------------------------------------------+
| category           | books                                                       |
+--------------------+-------------------------------------------------------------+
| Defensive Security | Android Security Internals, Designing Secure Software       |
| Offensive Security | Bug Bounty Bootcamp, Car Hacker's Handbook, Ethical Hacking |
+--------------------+-------------------------------------------------------------+

2 rows in set (0.01 sec)
</span></code></pre></div></div><br/><p>The query above groups the <b>books</b> by <b>category</b> and concatenates the titles of books within each category into a <b>single string</b>.</p><p><span>SUBSTRING() Function</span></p><p>This function will retrieve a substring from a string within a query, starting at a determined position. The length of this substring can also be specified.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT SUBSTRING(published_date, 1, 4) AS published_year FROM books;
+----------------+
| published_year |
+----------------+
| 2014           |
| 2021           |
| 2016           |
| 2021           |
| 2021           |
+----------------+

5 rows in set (0.00 sec)  
</span></code></pre></div></div><br/><p>In the query above, we can observe how it extracts the first <b>four</b> characters from the <b>published_date</b> column and stores them in the <b>published_year</b> column.</p><p><span>LENGTH() Function</span></p><p>This function returns the number of characters in a string. This includes spaces and punctuation. We can find an example below.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT LENGTH(name) AS name_length FROM books;
+-------------+
| name_length |
+-------------+
|          26 |
|          19 |
|          21 |
|          25 |
|          15 |
+-------------+

5 rows in set (0.00 sec)  
</span></code></pre></div></div><br/><p>As we can observe above, the query calculates the length of the string within the <b>name</b> column and stores it in a column named <b>name_length</b>.</p><p><span>Aggregate Functions</span></p><p>These functions aggregate the value of multiple rows within one specified criteria in the query; It can combine multiple values into one result.</p><p><span>COUNT() Function</span></p><p>This function returns the number of records within an expression, as the example below shows.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT COUNT(*) AS total_books FROM books;
+-------------+
| total_books |
+-------------+
|           5 |
+-------------+

1 row in set (0.01 sec)
</span></code></pre></div></div><br/><p>This query above counts the total number of rows in the <b>books</b> table. The result is <b>5</b>, as there are five books in the books table, and it's stored in the <b>total_books</b> column.</p><p><span>SUM() Function</span></p><p>This function sums all values (not NULL) of a determined column.</p><p><b>Note:</b> There is no need to execute this query. This is just for example purposes.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT SUM(price) AS total_price FROM books;
+-------------+
| total_price |
+-------------+
|      249.95 |
+-------------+

1 row in set (0.00 sec)
</span></code></pre></div></div><br/><p>The query above calculates the total sum of the <b>price</b> column. The result provides the aggregate price of all books in the column <b>total_price</b>.</p><p><span>MAX() Function</span></p><p>This function calculates the maximum value within a provided column in an expression.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT MAX(published_date) AS latest_book FROM books;
+-------------+
| latest_book |
+-------------+
| 2021-12-21  |
+-------------+

1 row in set (0.00 sec)
</span></code></pre></div></div><br/><p>The query above retrieves the latest publication (maximum value) date from the <b>books</b> table. The result <b>2021-12-21</b> is stored in the column <b>latest_book</b>.</p><p><span>MIN() Function</span></p><p>This function calculates the minimum value within a provided column in an expression.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT MIN(published_date) AS earliest_book FROM books;
+---------------+
| earliest_book |
+---------------+
| 2014-10-14    |
+---------------+

1 row in set (0.00 sec)
</span></code></pre></div></div><br/><p>The query above retrieves the earliest publication (minimum value) date from the <b>books</b> table. The result <b>2014-10-14</b> is stored in the <b>earliest_book</b> column.<br/></p></div>

## Conclusion

<div><h3><span>Conclusion</span></h3><p>Congratulations on completing SQL Fundamentals! This room has hopefully taught you the importance of databases in computing; with so many use cases (which we frequently interact with in our day-to-day lives), learning the fundamentals is a must if you want to pursue a career in cyber security. To round things off, let’s summarise everything that was covered in this room:</p><ul><li><b>Databases</b> are collections of organised data or information that are easily accessible and can be manipulated or analysed.</li><li>The two primary types of databases are <b>relational databases</b> (used to store structured data) and <b>non-relational databases</b> (used to store data in a non-tabular format).</li><li>Relational databases are made up of <b>Tables, columns and rows</b>. <b>Primary keys</b> can ensure a record is unique within a table, and <b>foreign keys</b> can allow for a relationship/connection to be made between two (or more) tables.</li><li><b>SQL</b> is an easy-to-learn programming language that can be used to interact with relational databases.</li><li><b>Database and Table statements</b> can be used to create/manipulate databases and tables.</li><li>CRUD Operations (<b>INSERT, SELECT, UPDATE</b> and <b>DELETE</b>) can be used to manage data in a database.</li><li>In SQL, we can use <b>clauses</b> to define how data should be retrieved, filtered, sorted, or grouped.</li><li>The efficient use of <b>operators</b> and <b>functions</b> can help us filter and manipulate data in SQL.</li></ul><p>That wraps up this room. Click the button below to complete the room!</p></div>
