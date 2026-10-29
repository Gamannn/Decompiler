pragma solidity ^0.5.0;

interface ENS {
  function owner( bytes32 _node ) external view returns (address);
  function setOwner( bytes32 _node, address _owner ) external;
  function setSubnodeOwner( bytes32 _node, bytes32 _label, address _owner )
    external;
}

interface Resolver {
  function setAddr( bytes32 _node, address _newAddr ) external;
  function setPubkey( bytes32 _node, bytes32 _x, bytes32 _y ) external;
}

interface ERC20 {
  function balanceOf( address owner ) external view returns (uint);
  function transfer( address _to, uint256 _value ) external returns (bool);
}

contract Registrar {
    ENS public theENS;
    Resolver public defaultResolver;
    bytes32 public myRootNode;
    address payable public beneficiary;
    uint public namefee = 500 szabo;
    uint public namekeyfee = 1500 szabo;
    uint public topicfee = 10 finney;
    event LabelRegistered( string label, address indexed owner );
    event TopicRegistered( string topic, address indexed owner );
    modifier isBeneficiary {
      require( msg.sender == beneficiary );
      _;
    }
    modifier canChange( string memory _label ) {
      address currentOwner = theENS.owner( toNode(_label) );
      require(    currentOwner == address(0x0)
               || currentOwner == msg.sender );
      _;
    }

    function toNode( string memory _label ) internal view returns (bytes32) {
      bytes32 labelhash = keccak256( abi.encodePacked(_label) );
      return keccak256( abi.encodePacked(myRootNode, labelhash) );
    }
    function sweepToken( address _erc20 ) external {
      ERC20 token = ERC20( _erc20 );
      token.transfer( beneficiary, token.balanceOf(address(this)) );
    }
    function setNameKeyFee( uint _newfee ) public isBeneficiary {
      namekeyfee = _newfee;
    }
    function changeDomainOwner( address payable _to ) external isBeneficiary {
      theENS.setOwner( myRootNode, _to );
    }
    function registerLabelAndKey( string calldata _label,
                                  bytes32 _x,
                                  bytes32 _y,
                                  address _owner ) payable external {
      require( msg.value >= namekeyfee );

      bytes32 labelhash = baseReg( _label, _owner );
      defaultResolver.setPubkey( toNode(_label), _x, _y );
      theENS.setSubnodeOwner( myRootNode, labelhash, _owner );
      emit LabelRegistered( _label, _owner );
    }
    function baseReg( string memory _label, address _owner )
    internal canChange(_label)
    returns (bytes32) {
      bytes32 labelhash = keccak256( abi.encodePacked(_label) );
      theENS.setSubnodeOwner( myRootNode, labelhash, address(this) );
      defaultResolver.setAddr( toNode(_label), _owner );
      return labelhash;
    }
    function registerTopic( string calldata _topic, address _owner )
    payable external {
      require( msg.value >= topicfee );

      bytes32 labelhash = baseReg( _topic, _owner );
      theENS.setSubnodeOwner( myRootNode, labelhash, _owner );
      emit TopicRegistered( _topic, _owner );
    }
    function setResolver( address _newresolver ) external isBeneficiary {
      defaultResolver = Resolver( _newresolver );
    }
    function sweepEther() external {
      beneficiary.transfer( address(this).balance );
    }
    function setNameFee( uint _newfee ) public isBeneficiary {
      namefee = _newfee;
    }
    function setTopicFee( uint _newfee ) public isBeneficiary {
      topicfee = _newfee;
    }
    function registerLabel( string calldata _label, address _owner ) payable
    external {
      require( msg.value >= namefee );

      bytes32 labelhash = baseReg( _label, _owner );
      theENS.setSubnodeOwner( myRootNode, labelhash, _owner );
      emit LabelRegistered( _label, _owner );
    }
    function changeBeneficiary( address payable _to ) external isBeneficiary {
      beneficiary = _to;
    }
    function () payable external {}
}

