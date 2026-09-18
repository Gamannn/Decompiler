pragma solidity ^0.4.18;

contract Authority {
    address public owner;
    address public authority;
    Resolver public resolver;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event AuthorityChanged(address indexed oldAuthority, address indexed newAuthority);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAuthority() {
        require(msg.sender == authority);
        _;
    }

    function setOwner(address _newOwner) external onlyAuthority {
        owner = _newOwner;
        emit OwnershipTransferred(owner, _newOwner);
    }
    function setResolver(address _resolver) external onlyAuthority {
        resolver = Resolver(_resolver);
    }
    function setAuthority(address newAuthority) external onlyOwner {
        if (newAuthority != address(this) && newAuthority != authority) {
            if (owner != address(0)) {
                require(resolver.isAuthorized(owner, newAuthority, this));
            }
            authority = newAuthority;
            emit AuthorityChanged(owner, newAuthority);
        }
    }
    function () payable external {
        if (msg.value > 0) revert();
        return resolver.delegatecall(msg.data);
    }
}
