This module only introduces the main data model and can be used as is to
manually store DNS records. It provides the main objects.

## Informations from the registrar

| Typology  | definition |
|-----------|:------------:|
| Registrant Contact   |   Legal owner of the domain |
| Administrative Contact   |   Partner who validates actions on this domain    |
| Tech Contact   |   Partner who realize actions on this domain |
| Billing Contact   |   Partner invoiced by the registrar |


## Odoo specific information

**invoice_partner_id** : Used to invoice your customer

**other_partner_id** : Mostly end user of the domain.

Eg, your customer (`invoice_partner_id`) ask you to manage one of his domain
and the DNS record pointing (AAA) to a service that is not owned by you customer.
In this case the other partner id different from invoice_partner_id and registrant_partner_id

We don't use end_user as a technical name, because, we thought that the dezfinition of this fielld is really closed from other_partner_id in other [OCA repos](https://github.com/OCA/account-analytic/blob/18.0/analytic_partner/models/account_analytic_line.py#L10)


## Other considerations

Additional modules for specific connectors need to be added to manage
the service provider connection.


