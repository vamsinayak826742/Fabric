CREATE TABLE [dbo].[Department] (
    [DeptID]   INT           NOT NULL,
    [DeptName] VARCHAR (100) NULL,
    [Location] VARCHAR (100) NULL,
    [Test]     INT           NULL
);


GO

ALTER TABLE [dbo].[Department]
    ADD PRIMARY KEY NONCLUSTERED ([DeptID] ASC) NOT ENFORCED;


GO

ALTER TABLE [dbo].[Department]
    ADD CONSTRAINT [UQ_Department_Test] UNIQUE NONCLUSTERED ([Test] ASC) NOT ENFORCED;


GO