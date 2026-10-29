pragma solidity ^0.4.24;

contract ResolverInterface {

    function getText(bytes32 node, string key) public view returns (string);
}

contract ResolverContract is Resolver {
    address public authority;
    address public owner;
    ResolverInterface public resolver;

    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    modifier onlyAuthority() {
        require(msg.sender == authority);
        _;
    }

    modifier onlySelfOrAuthority() {
        require(msg.sender == address(this) || msg.sender == authority);
        _;
    }

    constructor(address _authority, address _owner, address _resolver) public {
        authority = _authority;
        owner = _owner;
        resolver = ResolverInterface(_resolver);
    }
}

contract Authorizable is ResolverContract {
    event AuthorityChanged(address indexed previousAuthority, address indexed newAuthority);

    modifier onlyAuthorized {
        require(msg.sender == getAuthority(), "only authorized");
        _;
    }

    function getAuthority() public view returns (address) {
        return authority();
    }
}

contract Ownable is Authorizable {
    address private _owner;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(isOwner());
      _;
    }

    constructor () public {
      emit OwnershipTransferred(address(0), msg.sender);
      _owner = msg.sender;
    }
    function isOwner() public view returns (bool) {
      return msg.sender == _owner;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipTransferred(_owner, address(0));
      _owner = address(0);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
      require(newOwner != address(0));
      emit OwnershipTransferred(_owner, newOwner);
      _owner = newOwner;
    }
    function setOwner(address newOwner) external onlySelfOrAuthority {
        owner = newOwner;
        emit OwnerChanged(newOwner);
    }
    function setResolver(address resolver) external onlySelfOrAuthority {
        resolver = resolver;
    }
    function setAuthority(address _authority) external onlySelfOrAuthority {
        address oldAuthority = authority;
        authority = _authority;
        emit AuthorityChanged(oldAuthority, _authority);
    }
    function () external payable {
        if (msg.data.length == 0) {
            this;
        } else {
            resolver.delegatecall(msg.data);
        }
    }
}

contract ResolverAuthorizer is Ownable {
    mapping (bytes32 => bool) resolvers;

    event ResolverAdded(bytes32 indexed node, address indexed resolver);
    event ResolverRemoved(bytes32 indexed node, address indexed resolver);

    modifier onlyResolver(bytes32 node) {
        require(resolvers[node], "resolver does not exist");
        _;
    }

    function addResolver(bytes32 node, address resolver) external onlyOwner {
        require(!resolvers[node]);
        resolvers[node] = true;
        emit ResolverAdded(node, resolver);
    }

    function removeResolver(bytes32 node) external onlyOwner {
        require(resolvers[node]);
        delete resolvers[node];
        emit ResolverRemoved(node, node);
    }
}

contract TextResolver is ResolverAuthorizer {
    event TextChanged(bytes32 indexed node, string indexed key, string value);

    function setText(bytes32 node, string key, string value) external onlyResolver(node) {
        ResolverInterface resolver = ResolverInterface(resolverFor(node));
        resolver.setText(node, key, value);
        emit TextChanged(node, key, value);
    }

    function resolverFor(bytes32 node) public view returns (address) {
        return resolvers[node];
    }
}

contract ResolverManager is Ownable {
    event ResolverSet(bytes32 indexed node, address indexed resolver);

    mapping (bytes32 => address) resolvers;

    function setResolver(bytes32 node, address resolver) external onlyOwner {
        require(resolver != address(0));
        resolvers[node] = resolver;
        emit ResolverSet(node, resolver);
    }

    function resolverFor(bytes32 node) public view returns (address) {
        return resolvers[node];
    }
}

contract ResolverRegistry is ResolverManager {
    event ResolverRegistered(address indexed resolver);

    mapping (address => bool) registeredResolvers;

    function registerResolver(address resolver) external onlyOwner {
        require(resolver != address(0));
        require(!registeredResolvers[resolver]);

        registeredResolvers[resolver] = true;
        emit ResolverRegistered(resolver);
    }

    function resolverFor(bytes32 node) public view returns (address) {
        require(registeredResolvers[resolvers[node]], "unauthorized resolver");
        return super.resolverFor(node);
    }
}

contract Resolver is ResolverRegistry, TextResolver {
    event OwnerChanged(bytes32 indexed node, address indexed owner);

    mapping (bytes32 => address) owners;

    function setOwner(bytes32 node, address owner) external onlyResolver(node) {
        require(owner != address(0));
        owners[node] = owner;
        emit OwnerChanged(node, owner);
    }

    function ownerOf(bytes32 node) public view returns (address) {
        return owners[node];
    }
}



