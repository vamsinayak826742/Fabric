[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
shared #"AdventureWorks_Product_Categories csv" = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "a45b5a05-c0ba-4c9f-9c79-2d38cea66beb"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "8b100483-0da3-4e9d-98b0-1a56054efdc2"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "Files", ItemKind = "Folder"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Name = "CopyMultipleFiles_parameters"]}[Content],
  #"Navigation 4" = #"Navigation 3"{[Name = "AdventureWorks_Product_Categories.csv"]}[Content],
  #"Imported CSV" = Csv.Document(#"Navigation 4", [Delimiter = ",", Columns = 2, QuoteStyle = QuoteStyle.None]),
  #"Promoted headers" = Table.PromoteHeaders(#"Imported CSV", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"ProductCategoryKey", Int64.Type}, {"CategoryName", type text}})
in
  #"Changed column type";
shared #"AdventureWorks_Product_Subcategories csv" = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "a45b5a05-c0ba-4c9f-9c79-2d38cea66beb"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "8b100483-0da3-4e9d-98b0-1a56054efdc2"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "Files", ItemKind = "Folder"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Name = "CopyMultipleFiles_parameters"]}[Content],
  #"Navigation 4" = #"Navigation 3"{[Name = "AdventureWorks_Product_Subcategories.csv"]}[Content],
  #"Imported CSV" = Csv.Document(#"Navigation 4", [Delimiter = ",", Columns = 3, QuoteStyle = QuoteStyle.None]),
  #"Promoted headers" = Table.PromoteHeaders(#"Imported CSV", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"ProductSubcategoryKey", Int64.Type}, {"SubcategoryName", type text}, {"ProductCategoryKey", Int64.Type}})
in
  #"Changed column type";
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "Merge_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared Merge = let
  Source = Table.NestedJoin(#"AdventureWorks_Product_Subcategories csv", {"ProductCategoryKey"}, #"AdventureWorks_Product_Categories csv", {"ProductCategoryKey"}, "AdventureWorks_Product_Categories csv", JoinKind.LeftOuter),
  #"Expanded AdventureWorks_Product_Categories csv" = Table.ExpandTableColumn(Source, "AdventureWorks_Product_Categories csv", {"ProductCategoryKey", "CategoryName"}, {"ProductCategoryKey.1", "CategoryName"}),
  #"Choose columns" = Table.SelectColumns(#"Expanded AdventureWorks_Product_Categories csv", {"ProductSubcategoryKey", "SubcategoryName", "ProductCategoryKey", "CategoryName"})
in
  #"Choose columns";
shared Merge_DataDestination = let
  Pattern = Lakehouse.Contents([HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true, CreateNavigationProperties = false, EnableFolding = false]),
  Navigation_1 = Pattern{[workspaceId = "."]}[Data],
  Navigation_2 = Navigation_1{[lakehouseName = "DF_Lakehouse"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "Merge", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
