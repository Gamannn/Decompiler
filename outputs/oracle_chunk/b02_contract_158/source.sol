pragma solidity ^0.4.25;

library SafeMath {
    function add(uint a, uint b) internal pure returns (uint c) {
        c = a + b;
        require(c >= a);
    }
    function sub(uint a, uint b) internal pure returns (uint c) {
        require(b <= a);
        c = a - b;
    }
    function mul(uint a, uint b) internal pure returns (uint c) {
        c = a * b;
        require(a == 0 || c / a == b);
    }
    function div(uint a, uint b) internal pure returns (uint c) {
        require(b > 0);
        c = a / b;
    }
}

interface Snip3DInterface  {
    function() payable external;
   function offerAsSacrifice(address MN)
        external
        payable
        ;
         function withdraw()
        external
        ;
        function myEarnings()
        external
        view

        returns(uint256);
        function tryFinalizeStage()
        external;
    function sendInSoldier(address masternode, uint256 amount) external payable;
    function fetchdivs(address toupdate) external;
    function shootSemiRandom() external;
    function vaultToWallet(address toPay) external;
}

contract Slaughter3D {
    using SafeMath for uint;
    address public owner;
    address public newOwner;
    Snip3DInterface constant Snip3Dcontract_ = Snip3DInterface(0x31cF8B6E8bB6cB16F23889F902be86775bB1d0B3);
    uint256 public toSnipe;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function fetchvault ()  public {

        Snip3Dcontract_.vaultToWallet(address(this));
    }
    function sacUpto (address masternode)  public  {
       require(toSnipe> 0.1 ether);
        toSnipe = toSnipe.sub(0.1 ether);
        Snip3Dcontract_.sendInSoldier.value(0.1 ether)(masternode , 1);
    }
    function unfetchedVault()
        view
        public
        returns(uint256)
    {
        return ( Snip3Dcontract_.myEarnings())  ;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function () external payable{}
    function fetchBalance () onlyOwner public {
      uint256 tosend = address(this).balance.sub(toSnipe);
        msg.sender.transfer(tosend);
    }
    function harvestableBalance()
        view
        public
        returns(uint256)
    {
        uint256 tosend = address(this).balance.sub(toSnipe);
        return ( tosend)  ;
    }
    function sacUp ()  public payable {

        toSnipe = toSnipe.add(msg.value);
    }
}
