pragma solidity ^0.4.18;

contract Resolver {
    address public owner;
    address public authority;
    address public resolver;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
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
        OwnershipTransferred(owner, _newOwner);
    }
    function setResolver(address _resolver) external onlyAuthority {
        resolver = _resolver;
    }
    function setAuthority(address _authority) external onlyOwner {
        authority = _authority;
        Authority(authority).setResolver(resolver);
        OwnershipTransferred(owner, authority);
    }
    function () payable external {
        if (resolver != address(0)) {
            return resolver.delegatecall(msg.data);
        }
    }
}
