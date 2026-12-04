using CoreWCF;
using CoreWCF.Configuration;
using CoreWCF.Description;
using Microsoft.AspNetCore.HttpOverrides;
using ServiceCalc;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddServiceModelServices();
builder.Services.AddServiceModelMetadata();
builder.Services.AddSingleton<IServiceBehavior, UseRequestHeadersForMetadataAddressBehavior>();

var app = builder.Build();

// Ensure WSDL links use the public Elastic Beanstalk host when behind AWS nginx/load balancer
app.UseForwardedHeaders(new ForwardedHeadersOptions
{
    ForwardedHeaders = ForwardedHeaders.XForwardedFor | ForwardedHeaders.XForwardedProto
});

// Serve wwwroot/default.html at "/" for AWS Elastic Beanstalk HTTP 200 health checks
app.UseDefaultFiles(new DefaultFilesOptions
{
    DefaultFileNames = new List<string> { "default.html" }
});
app.UseStaticFiles();

app.UseServiceModel(serviceBuilder =>
{
    serviceBuilder.AddService<Service1>(options =>
    {
        options.DebugBehavior.IncludeExceptionDetailInFaults = true;
    });
    serviceBuilder.AddServiceEndpoint<Service1, IService1>(
        new BasicHttpBinding(), "/Service1.svc"
    );

    var metadataBehavior = app.Services.GetRequiredService<ServiceMetadataBehavior>();
    metadataBehavior.HttpGetEnabled = true;
});

app.Run();
