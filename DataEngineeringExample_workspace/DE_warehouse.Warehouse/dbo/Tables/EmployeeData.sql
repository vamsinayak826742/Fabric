CREATE TABLE [dbo].[EmployeeData] (
    [EmployeeID] INT                                                           NULL,
    [FirstName]  VARCHAR (50) MASKED WITH (FUNCTION = 'partial(1, "-", 2)')    NULL,
    [LastName]   VARCHAR (50) MASKED WITH (FUNCTION = 'default()')             NULL,
    [SSN]        CHAR (11) MASKED WITH (FUNCTION = 'partial(0, "XXX-XX-", 4)') NULL,
    [email]      VARCHAR (256) MASKED WITH (FUNCTION = 'email()')              NULL
);


GO