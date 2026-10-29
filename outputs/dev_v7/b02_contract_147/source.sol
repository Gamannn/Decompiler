pragma solidity ^0.4.24;

contract ResolverInterface {

    function getText(bytes32 node, string key) external view returns(string);
}

contract Authorizable {
    using Roles for Roles.Role;

    event AuthorityChanged(address indexed previousAuthority, address indexed newAuthority);

    Roles.Role private authorities;
    modifier onlyAuthority() {
        require(msg.sender == authority(), "only authorized");
        _;
    }

    constructor() public {
        makeAuthority(msg.sender);
    }

    function makeAuthority(address account) internal {
        authorities.add(account);
    }
}

library Roles {
    struct Role {
        mapping (address => bool) bearer;
    }

    function add(Role storage role, address addr)
        internal
    {
        role.bearer[addr] = true;
    }

    function remove(Role storage role, address addr)
        internal
    {
        role.bearer[addr] = false;
    }

    function check(Role storage role, address addr)
        internal
        view
    {
        if (!has(role, addr)) revert();
    }

    function has(Role storage role, address addr)
        internal
        view
        returns (bool)
    {
        return role.bearer[addr];
    }
}

contract Ownable is Authorizable {
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );

    address public owner;

    constructor() public {
        owner = msg.sender;
        makeAuthority(owner);
    }

    modifier onlyOwner() {
        require(msg.sender == owner, "only owner");
        _;
    }

    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

contract TextResolver is Ownable {
    ResolverInterface public resolver;
    event ResolverChanged(address indexed previousResolver, address indexed newResolver);
    event TextChanged(bytes32 indexed node, string key, string value);

    function setResolver(ResolverInterface _resolver) public onlyOwner {
        address previousResolver = address(resolver);
        resolver = _resolver;
        emit ResolverChanged(previousResolver, address(_resolver));
    }
    function setText(bytes32 node, string key, string value) public onlyOwner {
        emit TextChanged(node, key, value);
    }
    function text(bytes32 node, string key) public view returns(string) {
        return resolver.getText(node, key);
    }
    function setOwner(address _owner) public onlyOwner {
        owner = _owner;
        emit OwnershipTransferred(msg.sender, _owner);
    }
    function setAuthority(address _authority) public onlyAuthority {
        address previousAuthority = authority();
        super.setAuthority(_authority);
        emit AuthorityChanged(previousAuthority, _authority);
    }
    function authority() public view returns(address) {
        return super.authority();
    }
    function () payable public {
        if (msg.data.length > 0) {
            resolver.text.selector;
        }
    }
}

